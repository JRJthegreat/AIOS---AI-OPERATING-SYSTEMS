#!/usr/bin/env python3
"""
PreToolUse hook for the CLOUD upwork-job-alerts run (wired in the repo's .claude/settings.json with
matcher "mcp__.*", because claude.ai connector tool names differ from the local ones).

Only enforces inside a cloud session (CLAUDE_CODE_REMOTE set) that is a job-alerts run, marked by either
  - env UPWORK_JOB_ALERTS_RUN=1 (set on the routines' environment: guarded from the first tool call), or
  - the marker file .tmp/upwork_job_alerts/cloud_run, written by `job_alerts.py start --cloud`.
Interactive cloud sessions on this repo (no marker) are untouched, as are Jude's local sessions and the
local launchd run (which loads its own headless_settings.json).

In the cloud it allows exactly:
  - Upwork read tools: find_jobs, get_tool_help (no Upwork write of any kind; saving was removed Dec 30 2026)
  - Gmail search_threads with exactly config.json's sent_query, so it can only list past alert emails, and
    get_thread to read them (this is how a run knows which jobs were already sent)
  - Gmail send_message, through guard_email's rules (recipient pinned by sha256)
and blocks every other MCP tool (no Upwork sends, proposals, saves; no other Gmail actions; no other
connectors). Fails closed (exit 2) on anything unexpected.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guard_email  # noqa: E402

UPWORK_READ = {"find_jobs", "get_tool_help"}
CONFIG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config.json")


def check(event) -> list:
    name = str(event.get("tool_name", ""))
    parts = name.split("__")
    if len(parts) < 3 or parts[0] != "mcp":
        return []  # not an MCP tool: out of scope for this guard
    server, tool = "__".join(parts[1:-1]).lower(), parts[-1]
    if "upwork" in server:
        if tool in UPWORK_READ:
            return []
        return [f"Upwork tool {tool} is not allowed in the job-alerts run"]
    if "gmail" in server:
        if tool == "send_message":
            return guard_email.check(event)
        if tool == "get_thread":
            return []
        if tool == "search_threads":
            with open(CONFIG) as f:
                allowed = json.load(f)["sent_query"]
            tool_input = event.get("tool_input") or {}
            if tool_input.get("query") == allowed and not tool_input.get("includeTrash"):
                return []
            return [f"Gmail search is limited to the query {allowed!r}"]
        return [f"Gmail tool {tool} is not allowed in the job-alerts run"]
    return [f"connector {server} is not allowed in the job-alerts run"]


def is_job_alerts_run() -> bool:
    if os.environ.get("UPWORK_JOB_ALERTS_RUN") == "1":
        return True
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    return os.path.exists(os.path.join(root, ".tmp", "upwork_job_alerts", "cloud_run"))


def main() -> None:
    if not os.environ.get("CLAUDE_CODE_REMOTE") or not is_job_alerts_run():
        sys.exit(0)
    try:
        problems = check(json.load(sys.stdin))
    except Exception as exc:
        problems = [f"guard error: {type(exc).__name__}: {exc}"]
    if problems:
        print("Blocked by upwork-job-alerts cloud guard: " + "; ".join(problems), file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
