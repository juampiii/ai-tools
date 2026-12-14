import argparse
import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any
from uuid import uuid4

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.state import CompiledStateGraph
from langgraph.types import Command

from devflow.refine_feature.graph import build_graph
from devflow.shared.claude_cli_client import ClaudeCliLlmClient
from devflow.shared.config import SUPPORTED_TRACKERS, load_settings
from devflow.shared.errors import ClientError, ConfigError
from devflow.shared.git_client import SubprocessGitClient
from devflow.shared.story_store import FileStoryStore
from devflow.start_branch.cli import create_tracker

Prompt = Callable[[dict[str, Any]], dict[str, Any]]

DEFAULT_STORIES_DIR = Path("docs") / "stories"


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="refine-feature",
        description="Refines a work item into a user story, round by round.",
    )
    parser.add_argument("card_id", type=int, help="Work item id")
    parser.add_argument("-t", "--tracker", choices=SUPPORTED_TRACKERS, default=None)
    parser.add_argument(
        "--context-file",
        type=Path,
        default=None,
        help="Text file with business context that is not in the tracker (for example a wiki page)",
    )
    parser.add_argument("--language", default="Spanish", help="Language of the questions")
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Start again from scratch when the work item already has a saved refinement",
    )
    parser.add_argument(
        "--stories-dir",
        type=Path,
        default=DEFAULT_STORIES_DIR,
        help="Folder where docs/stories/<id>/ is written (default: docs/stories)",
    )
    return parser.parse_args(argv)


def prompt_reply(payload: dict[str, Any]) -> dict[str, Any]:
    if payload["round"] == 1:
        for warning in payload.get("warnings", []):
            print(f"Warning: {warning}")
    print(f"\nRound {payload['round']}\n{payload['summary']}\n")
    for item in payload["items"]:
        flag = "blocking" if item["blocking"] else "non-blocking"
        print(f"{item['id']}. [{flag}] {item['question']}")
        if item["proposal"]:
            source = f" (from: {item['source']})" if item["source"] else ""
            print(f"   Proposal, pending confirmation: {item['proposal']}{source}")
    text = input("\nYour reply ('ok' confirms all proposals, '/stop' stops): ").strip()
    if text.lower() == "/stop":
        return {"action": "stop"}
    return {"action": "reply", "text": text}


def prompt_close(payload: dict[str, Any]) -> dict[str, Any]:
    if payload.get("gaps"):
        print("\nThe review still sees these gaps:")
        for gap in payload["gaps"]:
            print(f"- {gap}")
        print("If you close, the story is written as 'Needs refinement' with them as questions.")
    else:
        print("\nNo blocking point is left.")
    print("Confirmed decisions:")
    for decision in payload["decisions"]:
        print(f"- {decision['question']} -> {decision['decision']}")
    if payload.get("out_of_scope"):
        print("\nYou set these out of scope (they will be written as exclusions):")
        for excluded in payload["out_of_scope"]:
            print(f"- {excluded['question']}")
    answer = input("Close the story? [y/N]: ").strip().lower()
    return {"action": "close" if answer in ("y", "yes", "s", "si", "sí") else "continue"}


def print_usage(usage: list[dict[str, Any]]) -> None:
    if not usage:
        return
    print("\nLLM usage:")
    for entry in usage:
        print(
            f"  {entry['node']:<10} {entry['model']:<28} "
            f"in {entry['input_tokens']:>6}  out {entry['output_tokens']:>6}  "
            f"cost {entry['cost']:.4f}"
        )
    print(
        f"  {'total':<10} {'':<28} in {sum(e['input_tokens'] for e in usage):>6}  "
        f"out {sum(e['output_tokens'] for e in usage):>6}  "
        f"cost {sum(e['cost'] for e in usage):.4f}"
    )


def run(
    graph: CompiledStateGraph,
    initial: dict[str, Any],
    reply: Prompt = prompt_reply,
    close: Prompt = prompt_close,
) -> int:
    config = {"configurable": {"thread_id": str(uuid4())}}
    result = graph.invoke(initial, config)

    while "__interrupt__" in result:
        payload = result["__interrupt__"][0].value
        decision = close(payload) if payload.get("kind") == "close" else reply(payload)
        result = graph.invoke(Command(resume=decision), config)

    print_usage(result.get("usage", []))
    if error := result.get("error"):
        print(f"Error: {error}", file=sys.stderr)
        return 1
    if result.get("outcome") == "ready":
        print(f"\nStory written: {result['story_path']}")
        return 0
    if result.get("outcome") == "closed_with_gaps":
        print(f"\nStory written with open questions: {result['story_path']}")
        return 0
    if result.get("outcome") == "stalled":
        print(f"\nNothing new to ask, but the story is not ready. Missing: {result.get('missing')}")
        _print_saved(result)
        return 0
    if result.get("outcome") == "stopped":
        print("\nStopped. A new run cannot resume it: it starts from scratch.")
        _print_saved(result)
        return 0
    print("\nStopped without closing.")
    _print_saved(result)
    return 0


def _print_saved(result: dict[str, Any]) -> None:
    if path := result.get("saved_path"):
        print(f"Progress saved in: {path}")


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)

    extra_context = ""
    if args.context_file is not None:
        try:
            extra_context = args.context_file.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"Error: could not read the context file: {exc}", file=sys.stderr)
            return 2

    try:
        settings = load_settings(tracker=args.tracker, require_llm=False)
    except ConfigError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    git = SubprocessGitClient(cwd=Path.cwd())
    try:
        tracker = create_tracker(settings, git)
    except ConfigError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2
    except ClientError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    graph = build_graph(
        tracker=tracker,
        llm=ClaudeCliLlmClient(),
        store=FileStoryStore(args.stories_dir),
        checkpointer=InMemorySaver(),
        language=args.language,
    )

    try:
        initial = {
            "card_id": args.card_id,
            "extra_context": extra_context,
            "overwrite": args.overwrite,
        }
        return run(graph, initial)
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
