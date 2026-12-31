"""Claude Code hook for a job that has an operating model: the change notice.

Copy it to <home>/.claude/hooks/job_hook.py, and run it on UserPromptSubmit. It reads
STATUS.md in <home>, and prints one line only when the model changed while the session
was open. Claude Code adds that line to the session. It never blocks: on any problem it
stays silent.

The model and the status page need no hook: the lines "@OPERATING-MODEL.md" and
"@STATUS.md" in the instructions file load them when a session opens.

  python job_hook.py --check    says which model version it reads, to test the set up
"""

import json
import re
import sys
import tempfile
from pathlib import Path

HOME = Path(__file__).resolve().parents[2]


def model_version(status):
    # Also reads "**Model version:** 1.3" and "Model version v1.3", because sessions reshape the line.
    match = re.search(r"Model version[^\w\n]*v?(\d+(?:\.\d+)*)\.?[ \t]*(.*)", status, re.IGNORECASE)
    return (match.group(1), match.group(2).strip(" \t*_")) if match else ("", "")


def check():
    path = HOME / "STATUS.md"
    version = model_version(path.read_text(encoding="utf-8"))[0] if path.exists() else ""
    if version:
        print(f"Reads {path}: model version {version}.")
    else:
        print(f'No line "Model version" found in {path}.')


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

    # The first prompt of a session only notes the version: the session opened with the model.
    if before and version and before != version:
        print(" ".join(filter(None, [
            f"The operating model changed from {before} to {version} while this session was open.",
            last_change,
            "Read OPERATING-MODEL.md again before you go on.",
        ])))


if __name__ == "__main__":
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        if "--check" in sys.argv[1:]:
            check()
        else:
            main()
    except Exception:
        pass
    sys.exit(0)
