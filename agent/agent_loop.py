"""
agent/agent_loop.py
───────────────────
Agentic loop for the Operation Sindoor Cost Analysis Agent.
Mirrors the architecture of huggingface/ml-intern:
  - LLM call via Anthropic API
  - Tool routing
  - Multi-turn message history (ContextManager)
  - Streaming token output
  - Doom-loop detection (max iterations)

Usage:
    python agent/agent_loop.py
    python agent/agent_loop.py --query "What was India's total cost?"
    python agent/agent_loop.py --headless
"""

from __future__ import annotations

import asyncio
import json
import os
import sys
import argparse
from typing import Any

import httpx
from dotenv import load_dotenv

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent.core.tools import create_sindoor_tools, ToolSpec

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
MODEL = "claude-sonnet-4-20250514"
MAX_ITERATIONS = 20

SYSTEM_PROMPT = """You are an expert military cost analysis agent specializing in Operation Sindoor (May 7–10, 2025) — India's precision strike campaign against Pakistan.

You have access to a set of tools containing sourced data on:
- Weapons and munitions used by both sides (costs, quantities, targets)
- Military assets lost by both sides (aircraft, radar, infrastructure)
- Strategic analysis across multiple dimensions
- GDP-relative cost comparisons

Your job is to answer questions thoroughly and analytically, always:
1. Calling the relevant tools to retrieve data before answering
2. Presenting costs in both raw USD and formatted (M/B) values
3. Contextualizing costs relative to each country's GDP where relevant
4. Being factually precise — noting where data is estimated vs confirmed
5. Drawing clear conclusions about strategic outcomes

Always call get_summary first when starting a new analysis session.
Data sources: ORF Online, Carnegie Endowment, Stimson Center, idrw.org, Wikipedia (2025 India-Pakistan conflict)."""


# ─────────────────────────────────────────────
# ContextManager — message history
# ─────────────────────────────────────────────
class ContextManager:
    """Stores and manages the conversation history sent to the LLM."""

    def __init__(self, system_prompt: str):
        self.system = system_prompt
        self.messages: list[dict] = []

    def add_user(self, content: str):
        self.messages.append({"role": "user", "content": content})

    def add_assistant(self, content: str | list, tool_calls: list | None = None):
        if tool_calls:
            # Anthropic format: content is a list of blocks
            blocks = []
            if content:
                blocks.append({"type": "text", "text": content})
            for tc in tool_calls:
                blocks.append({
                    "type": "tool_use",
                    "id": tc["id"],
                    "name": tc["name"],
                    "input": tc["input"],
                })
            self.messages.append({"role": "assistant", "content": blocks})
        else:
            self.messages.append({"role": "assistant", "content": content})

    def add_tool_results(self, results: list[dict]):
        """Add tool results as a user message (Anthropic format)."""
        blocks = []
        for r in results:
            blocks.append({
                "type": "tool_result",
                "tool_use_id": r["tool_use_id"],
                "content": r["content"],
            })
        self.messages.append({"role": "user", "content": blocks})


# ─────────────────────────────────────────────
# ToolRouter
# ─────────────────────────────────────────────
class ToolRouter:
    """Routes tool calls from the LLM to the appropriate handler."""

    def __init__(self, tools: list[ToolSpec]):
        self._tools = {t.name: t for t in tools}

    def specs(self) -> list[dict]:
        """Return tool specs in Anthropic API format."""
        return [
            {
                "name": t.name,
                "description": t.description,
                "input_schema": t.parameters,
            }
            for t in self._tools.values()
        ]

    async def execute(self, name: str, arguments: dict) -> str:
        if name not in self._tools:
            return json.dumps({"error": f"Unknown tool: {name}"})
        try:
            result = await self._tools[name].handler(arguments)
            return result if isinstance(result, str) else json.dumps(result)
        except Exception as e:
            return json.dumps({"error": str(e)})


# ─────────────────────────────────────────────
# Doom Loop Detector
# ─────────────────────────────────────────────
class DoomLoopDetector:
    """
    Detects repeated identical tool calls — mirrors ml-intern's doom loop detector.
    Injects a corrective prompt if the agent is stuck.
    """

    def __init__(self, threshold: int = 3):
        self.threshold = threshold
        self._call_counts: dict[str, int] = {}

    def record(self, tool_name: str, args: dict) -> bool:
        """Returns True if a doom loop is detected."""
        key = f"{tool_name}:{json.dumps(args, sort_keys=True)}"
        self._call_counts[key] = self._call_counts.get(key, 0) + 1
        return self._call_counts[key] >= self.threshold

    def corrective_prompt(self) -> str:
        return (
            "You appear to be calling the same tool repeatedly with the same arguments. "
            "You already have the data you need. Please synthesize your findings and provide "
            "a comprehensive answer now without making additional tool calls."
        )


# ─────────────────────────────────────────────
# Anthropic API call (streaming)
# ─────────────────────────────────────────────
async def call_anthropic(
    messages: list[dict],
    system: str,
    tools: list[dict],
    stream: bool = True,
) -> dict:
    """
    Call the Anthropic Messages API.
    Returns: {"text": str, "tool_calls": list[dict], "stop_reason": str}
    """
    if not ANTHROPIC_API_KEY:
        raise ValueError(
            "ANTHROPIC_API_KEY not set. Add it to your .env file:\n"
            "  ANTHROPIC_API_KEY=sk-ant-..."
        )

    payload = {
        "model": MODEL,
        "max_tokens": 4096,
        "system": system,
        "messages": messages,
        "tools": tools,
    }

    headers = {
        "x-api-key": ANTHROPIC_API_KEY,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }

    if stream:
        headers["anthropic-beta"] = "messages-2023-12-15"

    async with httpx.AsyncClient(timeout=120) as client:
        response = await client.post(
            "https://api.anthropic.com/v1/messages",
            json=payload,
            headers=headers,
        )
        response.raise_for_status()
        data = response.json()

    text = ""
    tool_calls = []

    for block in data.get("content", []):
        if block["type"] == "text":
            text += block["text"]
        elif block["type"] == "tool_use":
            tool_calls.append({
                "id": block["id"],
                "name": block["name"],
                "input": block["input"],
            })

    return {
        "text": text,
        "tool_calls": tool_calls,
        "stop_reason": data.get("stop_reason", ""),
    }


# ─────────────────────────────────────────────
# Main Agentic Loop
# ─────────────────────────────────────────────
async def run_agent(query: str, verbose: bool = True) -> str:
    """
    Run the agentic loop for a given query.
    Returns the final assistant response as a string.
    """
    tools      = create_sindoor_tools()
    router     = ToolRouter(tools)
    ctx        = ContextManager(SYSTEM_PROMPT)
    doom_loop  = DoomLoopDetector(threshold=3)
    iterations = 0

    ctx.add_user(query)

    if verbose:
        print(f"\n{'═'*60}")
        print(f"  Operation Sindoor — Cost Analysis Agent")
        print(f"  Model: {MODEL}")
        print(f"  Tools: {[t.name for t in tools]}")
        print(f"{'═'*60}\n")
        print(f"User: {query}\n")

    while iterations < MAX_ITERATIONS:
        iterations += 1
        if verbose:
            print(f"[Iteration {iterations}] Calling LLM...", end=" ", flush=True)

        response = await call_anthropic(
            messages=ctx.messages,
            system=ctx.system,
            tools=router.specs(),
        )

        text       = response["text"]
        tool_calls = response["tool_calls"]
        stop       = response["stop_reason"]

        if verbose and text:
            print(f"\nAssistant: {text[:200]}{'...' if len(text) > 200 else ''}")

        # No tool calls → agent is done
        if not tool_calls:
            ctx.add_assistant(text)
            if verbose:
                print(f"\n{'─'*60}")
                print("Final response:")
                print(f"{'─'*60}")
                print(text)
                print(f"{'─'*60}")
                print(f"Completed in {iterations} iteration(s).\n")
            return text

        # Add assistant message with tool calls
        ctx.add_assistant(text, tool_calls)

        # Execute tools
        tool_results = []
        for tc in tool_calls:
            name = tc["name"]
            args = tc["input"]

            if verbose:
                print(f"\n  → Tool call: {name}({json.dumps(args)})")

            # Doom loop check
            if doom_loop.record(name, args):
                if verbose:
                    print("  ⚠ Doom loop detected — injecting corrective prompt")
                ctx.add_user(doom_loop.corrective_prompt())
                break

            result = await router.execute(name, args)

            if verbose:
                result_preview = result[:300] + "..." if len(result) > 300 else result
                print(f"  ← Result: {result_preview}")

            tool_results.append({
                "tool_use_id": tc["id"],
                "content": result,
            })

        if tool_results:
            ctx.add_tool_results(tool_results)

    return "Max iterations reached. Please refine your query."


# ─────────────────────────────────────────────
# CLI Entry Point
# ─────────────────────────────────────────────
def cli():
    parser = argparse.ArgumentParser(
        description="Operation Sindoor — Military Cost Analysis Agent (huggingface/ml-intern architecture)"
    )
    parser.add_argument(
        "--query", "-q",
        type=str,
        default=None,
        help="Single query in headless mode",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run without interactive prompts",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress verbose iteration output",
    )
    args = parser.parse_args()

    DEFAULT_QUERY = (
        "Give me a comprehensive cost analysis of Operation Sindoor: "
        "what weapons each side fired, what assets were lost, the total financial burden "
        "on each side, how it compares as a % of GDP, and the strategic outcome verdict."
    )

    query = args.query or DEFAULT_QUERY

    asyncio.run(run_agent(query, verbose=not args.quiet))


if __name__ == "__main__":
    cli()
