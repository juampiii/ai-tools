import json
import subprocess
from pathlib import Path

import pytest

from devflow.shared.claude_cli_client import ClaudeCliLlmClient
from devflow.shared.errors import ClientError

SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}}}


def cli_output(**overrides) -> str:
    data = {
        "is_error": False,
        "result": '{"answer":"pong"}',
        "structured_output": {"answer": "pong"},
        "total_cost_usd": 0.0004,
        "usage": {
            "input_tokens": 2,
            "cache_creation_input_tokens": 1764,
            "cache_read_input_tokens": 10,
            "output_tokens": 53,
        },
        "modelUsage": {"claude-haiku-5-5": {}},
    }
    data.update(overrides)
    return json.dumps(data)


class FakeRunner:
    def __init__(self, stdout: str = "", returncode: int = 0, stderr: str = "", raises=None):
        self.stdout = stdout or cli_output()
        self.returncode = returncode
        self.stderr = stderr
        self.raises = raises
        self.calls: list[tuple[list[str], dict]] = []

    def __call__(self, args, **kwargs):
        self.calls.append((args, kwargs))
        if self.raises:
            raise self.raises
        return subprocess.CompletedProcess(args, self.returncode, self.stdout, self.stderr)


def make_client(runner: FakeRunner, environ=None) -> ClaudeCliLlmClient:
    return ClaudeCliLlmClient(
        runner=runner, executable="claude", cwd=Path("neutral"), environ=environ or {}
    )


def test_complete_sends_the_prompt_through_stdin_without_a_shell():
    runner = FakeRunner()

    make_client(runner).complete("hello", "Low", SCHEMA)

    args, kwargs = runner.calls[0]
    assert kwargs["input"] == "hello"
    assert "shell" not in kwargs
    assert args[:3] == ["claude", "-p", "--output-format"]


def test_complete_runs_a_plain_completion_without_tools_skills_mcp_or_session():
    runner = FakeRunner()

    make_client(runner).complete("hello", "Low", SCHEMA)

    args = runner.calls[0][0]
    assert args[args.index("--tools") + 1] == ""
    assert "--disable-slash-commands" in args
    assert "--strict-mcp-config" in args
    assert "--no-session-persistence" in args
    assert "--bare" not in args  # --bare ignores the subscription login


@pytest.mark.parametrize(
    ("complexity", "model"),
    [("Low", "haiku"), ("Medium", "sonnet"), ("High", "sonnet"), ("Max", "opus"), (None, "sonnet")],
)
def test_complete_maps_the_complexity_to_a_model(complexity, model):
    runner = FakeRunner()

    make_client(runner).complete("hello", complexity, SCHEMA)

    args = runner.calls[0][0]
    assert args[args.index("--model") + 1] == model


def test_complete_passes_the_json_schema_only_when_given():
    with_schema, without_schema = FakeRunner(), FakeRunner()

    make_client(with_schema).complete("p", "Low", SCHEMA)
    make_client(without_schema).complete("p", "Low", None)

    args = with_schema.calls[0][0]
    assert json.loads(args[args.index("--json-schema") + 1]) == SCHEMA
    assert "--json-schema" not in without_schema.calls[0][0]


def test_complete_removes_the_api_key_so_the_subscription_login_is_used():
    runner = FakeRunner()

    make_client(
        runner, environ={"ANTHROPIC_API_KEY": "secret", "ANTHROPIC_AUTH_TOKEN": "t", "PATH": "x"}
    ).complete("p", "Low", None)

    env = runner.calls[0][1]["env"]
    assert "ANTHROPIC_API_KEY" not in env
    assert "ANTHROPIC_AUTH_TOKEN" not in env
    assert env["PATH"] == "x"


def test_complete_runs_in_the_neutral_folder():
    runner = FakeRunner()

    make_client(runner).complete("p", "Low", None)

    assert runner.calls[0][1]["cwd"] == Path("neutral")


def test_complete_returns_the_structured_output_tokens_cost_and_model():
    response = make_client(FakeRunner()).complete("p", "Low", SCHEMA)

    assert json.loads(response.response) == {"answer": "pong"}
    assert response.model == "claude-haiku-5-5"
    assert response.input_tokens == 2 + 1764 + 10
    assert response.output_tokens == 53
    assert response.cost == 0.0004


def test_complete_returns_the_result_text_when_there_is_no_schema():
    runner = FakeRunner(stdout=cli_output(result="plain text", structured_output=None))

    response = make_client(runner).complete("p", "Low", None)

    assert response.response == "plain text"


def test_complete_raises_when_the_cli_reports_an_error():
    runner = FakeRunner(stdout=cli_output(is_error=True, result="Not logged in"))

    with pytest.raises(ClientError, match="Not logged in"):
        make_client(runner).complete("p", "Low", None)


def test_complete_raises_with_the_stderr_when_the_exit_code_is_not_zero():
    runner = FakeRunner(returncode=1, stderr="boom")

    with pytest.raises(ClientError, match="boom"):
        make_client(runner).complete("p", "Low", None)


def test_complete_raises_when_the_output_is_not_json():
    with pytest.raises(ClientError, match="expected format"):
        make_client(FakeRunner(stdout="not json")).complete("p", "Low", None)


def test_complete_raises_when_the_executable_is_missing():
    runner = FakeRunner(raises=FileNotFoundError())

    with pytest.raises(ClientError, match="not found"):
        make_client(runner).complete("p", "Low", None)


def test_complete_raises_on_timeout():
    runner = FakeRunner(raises=subprocess.TimeoutExpired("claude", 1))

    with pytest.raises(ClientError, match="in time"):
        make_client(runner).complete("p", "Low", None)
