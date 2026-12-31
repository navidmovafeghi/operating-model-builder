"""Print what the owner said in this job's earlier Claude Code sessions.

Read only: it opens the session files that Claude Code keeps on this computer, prints
text, and changes nothing. It makes no network call.

  python past_sessions.py                      the owner's messages, oldest first
  python past_sessions.py --since 2026-12-22   only from that day on
  python past_sessions.py --replies            also the end of the agent's reply to each
  --dir DIR                                    a folder that sessions were started in
                                               (default: the current folder); repeat for several
  --files DIR                                  a folder of session files that the owner kept
                                               or copied from another computer
  --until DATE                                 only up to that day
  --max N                                      the newest N messages (default 150)
  --chars N                                    cut each message at N characters (default 600)

Tool output, system notes, summaries and the work of other agents are left out.
Claude Code keeps these files for about 30 days unless the owner changed that. Their
format is Claude Code's own: when nothing can be read, ask the owner to export a session.
"""

import argparse
import json
import os
import re
import sys
from datetime import date, datetime
from pathlib import Path

SKIP_FLAGS = ("isMeta", "isCompactSummary", "isSidechain", "isVisibleInTranscriptOnly")
# Blocks that Claude Code or an editor adds around the owner's words, such as
# <system-reminder>. Their names hold a hyphen or an underscore; HTML tags do not.
MACHINE_BLOCK = re.compile(r"<([a-z][a-z0-9]*[-_][a-z0-9_-]*)\b[^>]*>.*?</\1>", re.S)
COMMAND = re.compile(r"<command-name>(.*?)</command-name>", re.S)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
INTERRUPTED = re.compile(r"\[Request interrupted by user[^\]]*\]")


def config_dir():
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")


def session_folders(folder):
    """Where Claude Code keeps the sessions that were started in this folder."""
    projects = config_dir() / "projects"
    found = []
    for path in {os.path.abspath(folder), str(Path(folder).resolve())}:
        name = re.sub(r"[^A-Za-z0-9]", "-", path)
        candidates = [projects / name]
        if len(name) > 200:  # long names are cut, and end in a hash
            candidates = sorted(projects.glob(name[:200] + "*"))
        found += [c for c in candidates if c.is_dir() and c not in found]
    return found


def text_of(entry):
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            block.get("text") or ""
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    return ""


def owner_text(entry):
    if any(entry.get(flag) for flag in SKIP_FLAGS):
        return ""
    origin = entry.get("origin")
    if isinstance(origin, dict) and origin.get("kind") not in (None, "human"):
        return ""
    text = text_of(entry)
    command = COMMAND.search(text)
    if command:
        args = COMMAND_ARGS.search(text)
        text = f"{command.group(1)} {args.group(1) if args else ''}"
    else:
        text = MACHINE_BLOCK.sub("", text)
    text = INTERRUPTED.sub("[the owner interrupted]", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def as_message(entry):
    """The entry in the form of a typed message when it can hold the owner's words, else None."""
    if entry.get("type") == "user":
        return entry
    queued = entry.get("attachment")
    if entry.get("type") == "attachment" and isinstance(queued, dict) and queued.get("type") == "queued_command":
        # Sent while the agent was at work.
        return {
            **queued,
            "message": {"content": queued.get("prompt")},
            "timestamp": queued.get("timestamp") or entry.get("timestamp"),
            "isSidechain": entry.get("isSidechain"),
        }
    return None


def when(entry):
    try:
        return datetime.fromisoformat(str(entry.get("timestamp")).replace("Z", "+00:00")).astimezone()
    except ValueError:
        return None


def read_sessions(folders):
    """Every message of the owner, with the last text the agent wrote in reply."""
    messages, seen, files = [], set(), 0
    for folder in folders:
        for path in sorted(folder.glob("*.jsonl")):
            files += 1
            current, order = None, 0.0
            try:
                handle = path.open(encoding="utf-8", errors="replace")
            except OSError:
                continue
            with handle:
                for line in handle:
                    try:
                        entry = json.loads(line)
                    except ValueError:
                        continue
                    if not isinstance(entry, dict):
                        continue
                    message = as_message(entry)
                    if message:
                        text = owner_text(message)
                        at = when(message)
                        # A session that was continued copies its earlier messages.
                        key = entry.get("uuid") or (text, str(at))
                        if text and key not in seen and (text, str(at)) not in seen:
                            seen.update({key, (text, str(at))})
                            order = at.timestamp() if at else order  # without a time, it stays after the one before
                            current = {"at": at, "order": order, "session": path.stem[:8], "text": text, "reply": ""}
                            messages.append(current)
                    elif entry.get("type") == "assistant" and current and not entry.get("isSidechain"):
                        reply = text_of(entry).strip()
                        if reply:
                            current["reply"] = reply
    messages.sort(key=lambda m: m["order"])
    return messages, files


def cut(text, chars):
    text = text.strip()
    return text if len(text) <= chars else text[:chars].rstrip() + f" [... {len(text) - chars} more characters]"


def main():
    parser = argparse.ArgumentParser(description="Print what the owner said in earlier Claude Code sessions.")
    parser.add_argument("--dir", action="append", help="a folder that sessions were started in; repeat for several")
    parser.add_argument("--files", action="append", help="a folder of session files kept or copied from elsewhere")
    parser.add_argument("--since", type=date.fromisoformat, help="first day, as YYYY-MM-DD")
    parser.add_argument("--until", type=date.fromisoformat, help="last day, as YYYY-MM-DD")
    parser.add_argument("--max", type=int, default=150, help="the newest N messages (default 150)")
    parser.add_argument("--chars", type=int, default=600, help="cut each message at N characters (default 600)")
    parser.add_argument("--replies", action="store_true", help="also the end of the agent's reply to each message")
    args = parser.parse_args()

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    kept = [Path(folder) for folder in args.files or []]
    asked = args.dir or ([] if kept else [os.getcwd()])
    folders = [folder for folder in kept if folder.is_dir()]
    folders += [found for folder in asked for found in session_folders(folder)]
    if not folders:
        print(f"No sessions found for {', '.join(asked + [str(k) for k in kept])}.")
        print(f"Claude Code keeps them in {config_dir() / 'projects'}, under the folder they were started in:")
        print("give that folder with --dir, or a folder of kept session files with --files.")
        return

    messages, files = read_sessions(folders)
    if not messages:
        print(f"Found {files} session files, but no message from the owner in them.")
        print("The format of these files is Claude Code's own and may have changed:")
        print("ask the owner to export a session with /export, and read that.")
        return

    dated = [m for m in messages if m["at"]]
    span = f"{dated[0]['at']:%Y-%m-%d} to {dated[-1]['at']:%Y-%m-%d}" if dated else "no dates"
    sessions = len({m["session"] for m in messages})
    picked = [
        m for m in messages
        if not m["at"]
        or ((not args.since or m["at"].date() >= args.since) and (not args.until or m["at"].date() <= args.until))
    ]
    shown = picked[-args.max:] if args.max > 0 else picked

    print(f"{sessions} sessions, {span}, {len(messages)} messages from the owner.")
    if len(picked) < len(messages):
        print(f"{len(picked)} of them are in the days asked for.")
    if len(shown) < len(picked):
        print(f"Showing the newest {len(shown)}. For the older ones, give --until with an earlier day.")

    last = None
    for message in shown:
        day = f"{message['at']:%Y-%m-%d}" if message["at"] else "no date"
        if (day, message["session"]) != last:
            last = (day, message["session"])
            print(f"\n== {day}, session {message['session']}")
        time = f"{message['at']:%H:%M}" if message["at"] else "--:--"
        print(f"[{time}] {cut(message['text'], args.chars)}")
        if args.replies and message["reply"]:
            tail = message["reply"][-args.chars:]
            print(f"    reply ends: {tail.strip()}")


if __name__ == "__main__":
    main()
