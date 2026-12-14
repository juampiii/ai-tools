import json
import os
import shutil
import subprocess
import tempfile
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

from devflow.shared.errors import ClientError
from devflow.shared.llm_client import Complexity, LlmResponse

# Each call starts a CLI process, so the timeout is generous.
DEFAULT_TIMEOUT_SECONDS = 180.0
MAX_ERROR_DETAIL_LENGTH = 300
DEFAULT_MODEL = "sonnet"
DEFAULT_MODELS: Mapping[str, str] = {
    "Low": "haiku",
    "Medium": "sonnet",
    "High": "sonnet",
    "VeryHigh": "opus",
    "Max": "opus",
}
SYSTEM_PROMPT = "You are a precise assistant. Answer only what the prompt asks for."

Runner = Callable[..., "subprocess.CompletedProcess[str]"]


class ClaudeCliLlmClient:
    """`LlmClient` that runs `claude -p`, so calls use the subscription of the logged-in CLI.

    The call is a plain text completion: no tools, no skills, no MCP servers, no saved session
    and a short system prompt, so the fixed cost of every call stays small. The prompt goes
    through stdin. The complexity picks the model alias (haiku, sonnet, opus).
    """

    def __init__(
        self,
        models: Mapping[str, str] | None = None,
        cwd: Path | None = None,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
        runner: Runner = subprocess.run,
        executable: str | None = None,
        environ: Mapping[str, str] | None = None,
    ) -> None:
        self._models = dict(models or DEFAULT_MODELS)
        # A neutral folder, so the project's CLAUDE.md files are not loaded into the prompt.
        self._cwd = cwd or Path(tempfile.gettempdir())
        self._timeout = timeout
        self._runner = runner
        self._executable = executable
        self._environ = environ

    def complete(
        self,
        prompt: str,
        complexity: Complexity | None,
        json_schema: dict[str, Any] | None,
    ) -> LlmResponse:
        model = self._models.get(complexity or "", DEFAULT_MODEL)
        args = self._build_args(model, json_schema)

        try:
            completed = self._runner(
                args,
                input=prompt,
                capture_output=True,
                text=True,
                encoding="utf-8",
                cwd=self._cwd,
                env=self._build_env(),
                timeout=self._timeout,
                check=False,
            )
        except FileNotFoundError as exc:
            raise ClientError("The `claude` executable was not found on PATH.") from exc
        except subprocess.TimeoutExpired as exc:
            raise ClientError("The Claude CLI did not respond in time.") from exc
        except OSError as exc:
            raise ClientError(f"Could not run the Claude CLI: {exc}") from exc

        if completed.returncode != 0:
            detail = (completed.stderr or completed.stdout).strip()[:MAX_ERROR_DETAIL_LENGTH]
            raise ClientError(
                f"The Claude CLI failed (exit {completed.returncode}): {detail or 'no detail'}"
            )
        return self._parse(completed.stdout, model, with_schema=json_schema is not None)

    def _build_args(self, model: str, json_schema: dict[str, Any] | None) -> list[str]:
        executable = self._executable or shutil.which("claude") or "claude"
        args = [
            executable,
            "-p",
            "--output-format",
            "json",
            "--model",
            model,
            "--tools",
            "",
            "--disable-slash-commands",
            "--strict-mcp-config",
            "--no-session-persistence",
            "--system-prompt",
            SYSTEM_PROMPT,
        ]
        if json_schema is not None:
            args += ["--json-schema", json.dumps(json_schema)]
        return args

    def _build_env(self) -> dict[str, str]:
        """The environment without API credentials, so the CLI uses the subscription login."""
        source = self._environ if self._environ is not None else os.environ
        credentials = {"ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"}
        return {key: value for key, value in source.items() if key not in credentials}

    @staticmethod
    def _parse(stdout: str, requested_model: str, with_schema: bool) -> LlmResponse:
        try:
            data = json.loads(stdout)
            if data.get("is_error"):
                raise ClientError(
                    f"The Claude CLI reported an error: {str(data.get('result'))[:300]}"
                )

            if with_schema and data.get("structured_output") is not None:
                text = json.dumps(data["structured_output"], ensure_ascii=False)
            else:
                text = data["result"]

            usage = data["usage"]
            model_usage = data.get("modelUsage") or {}
            return LlmResponse(
                response=text,
                model=next(iter(model_usage), requested_model),
                input_tokens=int(usage.get("input_tokens", 0))
                + int(usage.get("cache_creation_input_tokens", 0))
                + int(usage.get("cache_read_input_tokens", 0)),
                output_tokens=int(usage.get("output_tokens", 0)),
                cost=float(data.get("total_cost_usd", 0.0)),
            )
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            raise ClientError("The Claude CLI output does not have the expected format.") from exc
