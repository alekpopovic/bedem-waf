#!/usr/bin/env python3
"""BedemWAF development queue. Local files only. No shell or model invocation."""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
JOURNAL = "history.json"
PROGRESS = "PROGRESS.md"
RULES = """Read AGENTS.md, codex/RUN.md, codex/ARCHITECTURE.md and the named phase.
Run python3 codex/bedem.py next. Work on this ID only if it is current.
Start it before editing, or continue the active task. For a blocker, verify
the fix before resuming. Build the deliverable in next/ from first principles.
Keep the legacy deployment intact. No external service, telemetry, Coraza,
imported rule pack or live traffic. Use synthetic local tests. Record the
actual checks, outcomes and rollback with the tracker. Never mark skipped
requirements complete. Follow the repository completion workflow and stop
after this ID. Never publish a release, tag or deploy from a plan prompt."""


def require(test, why):
    if not test:
        raise ValueError(why)


def catalog(root):
    rows = []
    seen = set()
    phases = sorted((root / "plan").glob("*.md"))
    require(len(phases) == 24, "Expected 24 versioned phases")
    for index, path in enumerate(phases, 1):
        parts = path.read_text(encoding="utf8").strip().split("\n## ")
        require(path.name.startswith(f"{index:02}-") and len(parts) == 11, path.name)
        header = parts[0].splitlines()
        ver, title = header[0].removeprefix("# ").split(" · ", 1)
        require(ver not in seen and ver.startswith("v"), "Duplicate or invalid version")
        seen.add(ver)
        suite = parts[0].split("```sh\n")[1].split("\n```")[0]
        for number, part in enumerate(parts[1:], 1):
            heading, body = part.strip().split("\n\n", 1)
            key, name = heading.split(" · ", 1)
            require(key == f"BW-{len(rows) + 1:03}", "Invalid order at " + key)
            gate = number == 10
            require(name.startswith("Gate ") == gate, key + " gate placement")
            target, work, acceptance = body.split("\n\n")
            require(target.startswith("**Target** `next/") and ".." not in target, key)
            require(acceptance.startswith("**Acceptance** — ") and len(work) > 60, key)
            rows.append(dict(id=key, name=name, version=ver, phase=title,
                             goal=header[2], file="plan/" + path.name,
                             body=body, gate=gate, suite=suite,
                             depends=rows[-1]["id"] if rows else None))
    require(rows[-1]["version"] == "v2.0", "Final gate must be v2.0")
    require(len({r["name"] for r in rows}) == len(rows), "Duplicate prompt")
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
    return (f"{row['id']} · {row['name']} ({row['version']})\n"
            f"Read codex/{row['file']}\n{row['goal']}\n\n{row['body']}\n\n"
            + ("Required gate suite" if row["gate"] else "Phase suite when available")
            + " from the repository root\n" + row["suite"] + "\n\n" + RULES)


def progress(rows, pos, state):
    current = rows[pos]["id"] if pos < len(rows) else "All gates passed"
    lines = ["# BedemWAF development progress", "",
             f"**{pos} / {len(rows)} completed** · {current} · {state}", "",
             "Generated from [the event history](history.json). "
             "Follow [the execution contract](RUN.md) to update it.", "",
             "| Phase | Completed | Current state |", "| --- | ---: | --- |"]
    for i in range(0, len(rows), 10):
        row = rows[i]
        total = max(0, min(10, pos - i))
        stage = "done" if total == 10 else state if i <= pos else "waiting"
        lines.append(f"| [{row['version']} · {row['phase']}]({row['file']}) "
                     f"| {total}/10 | {stage} |")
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
        "bedem.py", JOURNAL, PROGRESS, "tools/test_bedem.py", "tools/board.html.in")]
    sources += list((root / "plan").glob("*.md"))
    sources += [p for p in (root / "brand").rglob("*") if p.is_file()
                and p.suffix.lower() in {".jpg", ".svg", ".png", ".ico", ".css",
                                            ".json", ".md", ".html", ".txt"}]
    payload = {p.relative_to(root).as_posix(): p.read_bytes() for p in sources
               if not p.is_symlink()}
    payload["Board.html"] = board(root, rows, pos, state).encode()
    payload["All-Prompts.md"] = ("# BedemWAF · Codex\n\n" + "\n\n".join(
        "## " + render_prompt(r) for r in rows) + "\n").encode()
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
    if cmd == "next" and current:
        if state != "ready":
            print("Most recent event:", events[-1].get("note", "started"))
        print(render_prompt(current))


def main(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for cmd in ("check", "sync", "next", "status", "board", "export"):
        sub.add_parser(cmd)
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
        with (root / "bedem.py").open() as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            execute(parser.parse_args(argv), root)
    except (ValueError, OSError, TypeError, KeyError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
