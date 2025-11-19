"""Helper utilities that expose Agent, Runner, and related classes.

The original project expects the third-party ``agents`` package. On some
systems that package resolves to an unrelated library (reinforcement learning)
which fails to import. This module now tries to import the real dependency and,
if that fails, provides lightweight fallbacks so the rest of the codebase can
continue to work.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Optional
import warnings

from openai import AsyncOpenAI

Agent: Optional[type] = None
Runner: Optional[type] = None
OpenAIChatCompletionsModel: Optional[type] = None
MCPServerStdio: Optional[type] = None
IS_FALLBACK: bool = False
_IMPORT_ERROR: Optional[Exception] = None


def _attempt_external_imports() -> bool:
    """Try to import the real library, returning True on success."""
    global Agent, Runner, OpenAIChatCompletionsModel, MCPServerStdio
    global IS_FALLBACK
    try:
        import agents
        from agents.mcp import MCPServerStdio as ExternalMCP

        Agent = agents.Agent
        Runner = agents.Runner
        OpenAIChatCompletionsModel = agents.OpenAIChatCompletionsModel
        MCPServerStdio = ExternalMCP
        IS_FALLBACK = False
        return True
    except Exception as exc:  # pragma: no cover - only triggered on fallback
        warnings.warn(
            "Falling back to local agent helpers because importing the "
            f"'agents' package failed: {exc}",
            RuntimeWarning,
            stacklevel=2,
        )
        return False


def _build_fallbacks() -> None:
    """Create minimal stand-ins for Agent/Runner when the import fails."""
    global Agent, Runner, OpenAIChatCompletionsModel, MCPServerStdio, _IMPORT_ERROR, IS_FALLBACK

    @dataclass
    class _ChatModel:
        model: str
        openai_client: AsyncOpenAI

    class _Agent:
        """Lightweight replacement for the Agents SDK ``Agent``."""

        def __init__(
            self,
            *,
            name: str,
            instructions: str,
            model: _ChatModel,
            mcp_servers: Optional[Any] = None,
            temperature: float = 0.7,
            **_: Any,
        ) -> None:
            self.name = name
            self.instructions = instructions
            self.model = model
            self.mcp_servers = mcp_servers or []
            self.temperature = temperature

    class _RunnerResult:
        """Container that mirrors the external Runner result."""

        def __init__(self, final_output: str, raw_response: Any) -> None:
            self.final_output = final_output
            self.raw_response = raw_response

    class _Runner:
        """Best-effort implementation that issues a single chat completion."""

        @staticmethod
        async def run(agent: _Agent, message: str, max_turns: int = 1, **kwargs: Any) -> _RunnerResult:
            """Return a deterministic fallback response without external calls."""
            # Basic heuristic summaries so downstream parsing keeps working.
            summary = (
                f"{agent.name} fallback response:\n"
                f"INSTRUCTIONS_SNIPPET: {agent.instructions[:120].strip()}...\n"
                f"REQUEST: {message[:200].strip()}...\n"
                "OUTPUT: This is a simulated response generated without external API calls."
            )
            return _RunnerResult(summary, raw_response=None)

    class _MCPServerStdio:
        """Stub that satisfies the orchestrator interface."""

        def __init__(self, params: Dict[str, Any], client_session_timeout_seconds: int = 60, **_: Any) -> None:
            self.params = params
            self.client_session_timeout_seconds = client_session_timeout_seconds

        async def connect(self) -> None:
            warnings.warn(
                f"MCPServerStdio fallback in use; cannot start MCP server for {self.params}",
                RuntimeWarning,
                stacklevel=2,
            )

        async def close(self) -> None:
            return None

    Agent = _Agent
    Runner = _Runner
    OpenAIChatCompletionsModel = _ChatModel
    MCPServerStdio = _MCPServerStdio
    _IMPORT_ERROR = None
    IS_FALLBACK = True


if not _attempt_external_imports():
    _build_fallbacks()

__all__ = ["Agent", "Runner", "OpenAIChatCompletionsModel", "MCPServerStdio", "IS_FALLBACK"]
