"""Claude Code hook for a job that has an operating model.

Copy it to <home>/.claude/hooks/job_hook.py. It reads STATUS.md in <home> and prints text
that Claude Code adds to the session. It never blocks: on any problem it stays silent.

  SessionStart      prints STATUS.md, so that the session knows where the work stands
  UserPromptSubmit  prints one line, only when the model changed while the session was open
"""

import json
import re
import sys
import tempfile
from pathlib import Path

HOME = Path(__file__).resolve().parents[2]
MAX_LINES = 100


def model_version(status):
    # Also reads "**Model version:** 1.3" and "Model version v1.3", because sessions reshape the line.
    match = re.search(r"Model version[^\w\n]*v?(\d+(?:\.\d+)*)\.?[ \t]*(.*)", status, re.IGNORECASE)
    return (match.group(1), match.group(2).strip(" \t*_")) if match else ("", "")


def main():
    event = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
    status = (HOME / "STATUS.md").read_text(encoding="utf-8")
    version, last_change = model_version(status)

    session = re.sub(r"[^\w-]", "", str(event.get("session_id", "")))[:80] or "unknown"
    folder = Path(tempfile.gettempdir()) / "operating-model"
    folder.mkdir(exist_ok=True)
    seen = folder / f"{session}.txt"
    before = seen.read_text(encoding="utf-8") if seen.exists() else ""
    if version:
        seen.write_text(version, encoding="utf-8")

    name = event.get("hook_event_name")
    if name == "SessionStart":
        lines = status.splitlines()
        print("The status of this job, from STATUS.md. Use it to work, and do not recite it.\n")
        print("\n".join(lines[:MAX_LINES]))
        if len(lines) > MAX_LINES:
            print(f"\n({len(lines) - MAX_LINES} more lines are in STATUS.md.)")
    elif name == "UserPromptSubmit" and before and version and before != version:
        print(" ".join(filter(None, [
            f"The operating model changed from {before} to {version} while this session was open.",
            last_change,
            "Read OPERATING-MODEL.md again before you go on.",
        ])))


if __name__ == "__main__":
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        main()
    except Exception:
        pass
    sys.exit(0)
