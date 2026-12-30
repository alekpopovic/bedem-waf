#!/usr/bin/env python3
"""BedemWAF development queue. Only the run subcommand launches Codex."""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import shlex
from itertools import groupby
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
JOURNAL = "history.json"
PROGRESS = "PROGRESS.md"


def require(test, why):
    if not test:
        raise ValueError(why)


def catalog(root):
    rows = json.loads((root / "catalog.json").read_text(encoding="utf8"))
    require(isinstance(rows, list) and len(rows) == 800, "Expected 800 tasks")
    paths = {p.relative_to(root).as_posix() for p in (root / "prompts").rglob("*.md")}
    require(len(paths) == 800, "Expected 800 Markdown prompts")
    groups = {}
    for i, r in enumerate(rows, 1):
        key = f"BW-{i:03}"
        require(r["id"] == key and r["depends"] == (f"BW-{i-1:03}" if i > 1 else None),
                "Incorrect sequence at " + key)
        require(r["effort"] in ("medium", "high", "xhigh"), key + " effort")
        require(r["file"] in paths and r["file"].endswith("/" + key + ".md"), key)
        paths.remove(r["file"])
        require(r["plan"] == "plan/" + Path(r["file"]).parent.name + ".md", key)
        if r["plan"] not in groups:
            groups[r["plan"]] = (root / r["plan"]).read_text(encoding="utf8")
        require(f"({('../' + r['file'])})" in groups[r["plan"]], key + " missing index link")
        prompt = (root / r["file"]).read_text(encoding="utf8")
        require(prompt.startswith(f"# {key} · {r['name']}\n")
                and f"**Reasoning** `{r['effort']}`" in prompt
                and f"**Primary output** `{r['target']}`" in prompt
                and all("## " + section in prompt for section in (
                    "Assignment", "Required edge case", "Safety and performance",
                    "Validation", "Acceptance and recovery", "Codex execution"))
                and len(prompt.split()) >= 360, key + " incomplete prompt")
        r["prompt"] = prompt
        r["body"] = prompt.split("## Assignment\n\n")[1].split("\n\n## System context")[0]
        final = i == len(rows) or rows[i]["plan"] != r["plan"]
        require(r["gate"] == final and (r["kind"] == "gate") == final, key + " gate")
    require(len(groups) == 24 and sum(r["gate"] for r in rows) == 24
            and rows[-1]["version"] == "v2.0", "Expected 24 phases through v2.0")
    require(len({r["name"] for r in rows}) == len(rows), "Duplicate task")
    return rows


def replay(rows, events):
    require(isinstance(events, list), "Expected an array of events")
    pos, state = 0, "ready"
    transitions = {("ready", "start"): "active", ("active", "block"): "blocked",
                   ("active", "note"): "active", ("blocked", "resume"): "active",
                   ("active", "done"): "ready"}
    for e in events:
        require(isinstance(e, dict) and pos < len(rows), "Invalid extra event")
        require(e.get("id") == rows[pos]["id"], "Expected " + rows[pos]["id"])
        action = e["action"]
        require((state, action) in transitions, f"Cannot {action} while {state}")
        fields = {"id", "action", "at"}
        if action != "start":
            fields.add("note")
        if action == "done":
            fields.update(["checks", "rollback"])
        require(set(e) == fields, "Incorrect event fields")
        for k in fields:
            val = e[k]
            require(isinstance(val, str) and val.strip() and len(val) <= 800
                    and val.isprintable(), "Missing or invalid " + k)
        require(dt.datetime.fromisoformat(e["at"]).utcoffset() == dt.timedelta(0),
                "Expected a UTC event timestamp")
        state = transitions[(state, action)]
        if action == "done":
            pos += 1
    return pos, state if pos < len(rows) else "complete"


def render_prompt(row):
    return row["prompt"]


def progress(rows, pos, state):
    current = rows[pos]["id"] if pos < len(rows) else "All gates passed"
    lines = ["# BedemWAF development progress", "",
             f"**{pos} / {len(rows)} completed** · {current} · {state}", "",
             "Generated from [the event history](history.json). "
             "Follow [the execution contract](RUN.md) to update it.", "",
             "| Phase | Completed | Current state |", "| --- | ---: | --- |"]
    i = 0
    for plan, items in groupby(rows, key=lambda r: r["plan"]):
        group = list(items)
        row, size = group[0], len(group)
        total = max(0, min(size, pos - i))
        stage = "done" if total == size else state if i <= pos else "waiting"
        lines.append(f"| [{row['version']} · {row['phase']}]({plan}) "
                     f"| {total}/{size} | {stage} |")
        i += size
    return "\n".join(lines) + "\n"


def board(root, rows, pos, state):
    data = [{**r, "status": "done" if i < pos else state if i == pos else "waiting",
             "prompt": render_prompt(r)} for i, r in enumerate(rows)]
    js = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return (root / "tools/board.html.in").read_text(encoding="utf8").replace("@@DATA@@", js)


def atomic(path, text):
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf8",
                                     delete=False) as tmp:
        tmp.write(text)
        tmp.flush()
        os.fsync(tmp.fileno())
    os.chmod(tmp.name, 0o644)
    os.replace(tmp.name, path)


def bundle(root, dest, rows, pos, state):
    """Export a portable, deterministic snapshot. Include only pack sources."""
    sources = [root / name for name in (
        "README.md", "RUN.md", "ARCHITECTURE.md", "COVERAGE.md", "KUBERNETES.md",
        "catalog.json", "bedem.py", JOURNAL, PROGRESS, "tools/test_bedem.py", "tools/board.html.in")]
    sources += list((root / "prompts").rglob("*.md"))
    sources += list((root / "plan").glob("*.md"))
    sources += [p for p in (root / "brand").rglob("*") if p.is_file()
                and p.suffix.lower() in {".jpg", ".svg", ".png", ".ico", ".css",
                                            ".json", ".md", ".html", ".txt"}]
    payload = {p.relative_to(root).as_posix(): p.read_bytes() for p in sources
               if not p.is_symlink()}
    payload["Board.html"] = board(root, rows, pos, state).encode()
    payload["All-Prompts.md"] = ("# BedemWAF · Codex\n\n" + "\n\n".join(
        render_prompt(r).replace("# BW-", "## BW-", 1) for r in rows) + "\n").encode()
    payload["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(payload[k]).hexdigest()}  {k}\n" for k in sorted(payload)).encode()
    with zipfile.ZipFile(dest, "w") as z:
        for k in sorted(payload):
            info = zipfile.ZipInfo("codex/" + k)
            info.external_attr = 0o100644 << 16
            z.writestr(info, payload[k], compress_type=zipfile.ZIP_DEFLATED)


def execute(args, root):
    rows = catalog(root)
    events = json.loads((root / JOURNAL).read_text(encoding="utf8"))
    pos, state = replay(rows, events)
    cmd = args.cmd
    current = rows[pos] if pos < len(rows) else None
    if cmd in ("start", "note", "block", "resume", "done"):
        entry = dict(id=args.id, action=cmd,
                     at=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
        for field in ("note", "checks", "rollback"):
            if hasattr(args, field):
                entry[field] = getattr(args, field).strip()
        events.append(entry)
        pos, state = replay(rows, events)
        atomic(root / JOURNAL, json.dumps(events, indent=2, ensure_ascii=False) + "\n")
        current = rows[pos] if pos < len(rows) else None
    expected = progress(rows, pos, state)
    if cmd in ("start", "note", "block", "resume", "done", "sync"):
        atomic(root / PROGRESS, expected)
    elif cmd in ("check", "export", "board"):
        require((root / PROGRESS).read_text(encoding="utf8") == expected,
                "Progress out of date. Run sync after reviewing history.")
        require((root / "tools/board.html.in").read_text().count("@@DATA@@") == 1,
                "Board needs exactly one data slot")
        if cmd != "check":
            dest = root / "dist"
            dest.mkdir(exist_ok=True)
            if cmd == "board":
                dest /= "Board.html"
                atomic(dest, board(root, rows, pos, state))
            else:
                dest /= "BedemWAF-Codex-to-v2.0.zip"
                bundle(root, dest, rows, pos, state)
            print(dest)
    elif cmd == "show":
        selected = next((r for r in rows if r["id"] == args.id), None)
        require(selected, "Unknown ID")
        print(render_prompt(selected))
        return
    elif cmd == "log":
        print(json.dumps([e for e in events if not args.id or e["id"] == args.id],
                         indent=2, ensure_ascii=False))
        return
    print(f"{pos}/{len(rows)} done · {state} · " + (current["id"] if current else "end"))
    if current:
        print("Reasoning:", current["effort"], "·", current["file"])
    if cmd == "next" and current:
        if state != "ready":
            print("Most recent event:", events[-1].get("note", "started"))
        print(render_prompt(current))


def launch(args, root):
    # A separate advisory lock lets the child call the tracker without deadlock.
    with (root / "RUN.md").open() as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        rows = catalog(root)
        def position():
            events = json.loads((root / JOURNAL).read_text(encoding="utf8"))
            pos, state = replay(rows, events)
            require((root / PROGRESS).read_text(encoding="utf8") == progress(rows, pos, state),
                    "Stale progress. Review history before sync.")
            return pos, state

        pos, state = position()
        require(state in ("ready", "active"), "Queue is " + state)
        row = rows[pos]
        level = args.effort or row["effort"]
        command = ["codex", "exec", "-c", f'model_reasoning_effort="{level}"', "-"]
        print(row["id"], row["file"], shlex.join(command), flush=True)
        if args.dry_run:
            return
        require((root.parent / "AGENTS.md").is_file() and (root.parent / ".git").exists(),
                "Run from the checked-out BedemWAF repository")
        prompt = row["prompt"]
        if args.effort:
            prompt = prompt.replace(f"**Reasoning** `{row['effort']}`",
                                    f"**Reasoning** `{level}` (operator override)", 1)
        child = subprocess.run(command, input=prompt, text=True, encoding="utf8", cwd=root.parent)
        require(child.returncode == 0, f"Codex exited {child.returncode}. Inspect status and log.")
        require(position()[0] == pos + 1, "Expected one verified completion. Inspect status and log.")
        print(row["id"], "recorded. Verify commit and push in the session report.")


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for cmd in ("check", "sync", "next", "status", "board", "export"):
        sub.add_parser(cmd)
    run = sub.add_parser("run", help="Launch Codex CLI for the current task only")
    run.add_argument("--dry-run", action="store_true")
    run.add_argument("--effort", choices=("medium", "high", "xhigh"))
    sub.add_parser("log").add_argument("id", nargs="?")
    for cmd in ("show", "start", "block", "note", "resume", "done"):
        p = sub.add_parser(cmd)
        p.add_argument("id")
        if cmd not in ("show", "start"):
            p.add_argument("--note", required=True)
        if cmd == "done":
            p.add_argument("--checks", required=True)
            p.add_argument("--rollback", required=True)
    try:
        args = parser.parse_args(argv)
        if args.cmd == "run":
            return launch(args, root)
        with (root / "bedem.py").open() as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            execute(args, root)
    except (ValueError, OSError, TypeError, KeyError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
