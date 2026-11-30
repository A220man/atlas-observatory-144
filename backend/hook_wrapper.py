#!/usr/bin/env python3
"""
Thin, fail-open hook wrapper for Claude Code.
No login shell spawn in common path.
Worker unavailable returns {continue:true} exit 0.
"""
import sys
import json
import os
import time
import asyncio
from pathlib import Path

API_BASE = os.environ.get("CLAUDE_MEM_API_BASE", "http://127.0.0.1:8000")
TIMEOUT_MS = int(os.environ.get("CLAUDE_MEM_HOOK_TIMEOUT_MS", "5000"))

# A hook must never block the harness. The availability probe is capped well
# below the wire timeout so a wedged or wrong-family listener degrades in
# bounded time instead of consuming the whole hook budget.
PROBE_TIMEOUT_S = min(TIMEOUT_MS / 1000.0, 1.0)


def api_candidates() -> list:
    """Worker base URLs to probe, in preference order.

    ``localhost`` is never used: on hosts where it resolves to ``::1`` first a
    worker bound to ``127.0.0.1`` would look permanently unreachable. An
    explicit ``CLAUDE_MEM_API_BASE`` is tried verbatim, then the loopback
    literal, then the IPv6 loopback as a last resort.
    """
    candidates = []
    for base in (API_BASE, "http://127.0.0.1:8000", "http://[::1]:8000"):
        if base not in candidates:
            candidates.append(base)
    return candidates


async def worker_available() -> bool:
    """Bounded, fail-open liveness probe. Never raises, never blocks long."""
    try:
        import httpx
    except Exception:
        return False
    timeout = PROBE_TIMEOUT_S
    for base in api_candidates():
        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                resp = await client.get(f"{base}/health")
            if resp.status_code == 200 and resp.json().get("status") == "ok":
                return True
        except Exception:
            continue
    return False

def fallback_response(reason: str) -> str:
    """Always return continue=true with exit 0."""
    return json.dumps({"continue": True, "suppressOutput": True, "reason": reason})

def hooks_disabled() -> bool:
    """True when the operator has disabled hooks (zero-work short-circuit)."""
    return (
        os.environ.get("CLAUDE_MEM_DISABLE", "").strip() not in ("", "0", "false", "False")
        or os.environ.get("CLAUDE_MEM_DISABLE_TOOL_HOOKS", "").strip() not in ("", "0", "false", "False")
    )

async def main():
    # Zero-work path: do not read stdin, do not import handlers.
    if hooks_disabled():
        print(fallback_response("hooks_disabled"))
        return

    if len(sys.argv) < 2:
        print(fallback_response("missing_hook_type"))
        return
    
    hook_type = sys.argv[1]
    start_time = time.perf_counter()
    
    # Read stdin once, defensively
    try:
        stdin_data = sys.stdin.read()
        payload = json.loads(stdin_data) if stdin_data.strip() else {}
    except Exception:
        payload = {}
    
    handlers = {
        "session_start": lambda p: fallback_response("session_start_ok"),
        "user_prompt_submit": lambda p: fallback_response("user_prompt_submit_ok"),
        "pre_tool_use": lambda p: fallback_response("pre_tool_use_ok"),
        "post_tool_use": lambda p: fallback_response("post_tool_use_ok"),
        "stop": lambda p: fallback_response("stop_ok"),
        "notification": lambda p: fallback_response("notification_ok"),
    }
    
    handler = handlers.get(hook_type)
    if handler:
        try:
            result = handler(payload)  # sync call, no await
            print(result)
        except Exception as e:
            print(fallback_response(f"handler_error: {str(e)[:50]}"))
    else:
        print(fallback_response("unknown_hook_type"))
    
    elapsed_ms = (time.perf_counter() - start_time) * 1000
    if elapsed_ms > 100:
        print(f"[hook_wrapper] {hook_type} took {elapsed_ms:.1f}ms", file=sys.stderr)

if __name__ == "__main__":
    asyncio.run(main())
