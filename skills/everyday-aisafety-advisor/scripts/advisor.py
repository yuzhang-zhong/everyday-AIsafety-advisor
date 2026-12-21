#!/usr/bin/env python3
"""Offline tracker and bilingual catalog renderer for Everyday AI Safety Advisor."""

import argparse
from contextlib import contextmanager
from datetime import date, datetime, timezone
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "references"
CATALOG = REFERENCES / "advice.json"
SCHEMA_VERSION = 1
LANGUAGES = ("en", "zh-CN")
PHASES = {
    "en": "Phase",
    "zh-CN": "阶段",
}
SECRET_PATTERNS = (
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"\b(?:gh[pousr]_|github_pat_|sk-[A-Za-z0-9_-]{12,}|xox[baprs]-|AKIA[A-Z0-9]{16})",
    r"\bBearer\s+[A-Za-z0-9._~+/-]{15,}",
    r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}",
    r"\b(?:password|passwd|passphrase|otp|one[- ]time code|recovery code|api[-_ ]?(?:key|token)|secret|token|密码|口令|验证码|恢复码|令牌)\s*[:=：]\s*\S+",
    r"\b[A-Fa-f0-9]{32,}\b",
    r"\b(?:\d[ -]?){13,18}\b",
)
EMPTY_EVIDENCE = {
    "done", "complete", "completed", "yes", "ok", "okay", "i did it", "finished",
    "i have completed it", "i have done it", "it is done", "all done", "task done",
    "完成", "已完成", "好了", "是", "好", "做完了", "我做完了", "我完成了", "已经完成了",
}


class AdvisorError(Exception):
    pass


def localized(value, language):
    return value[language]


def read_catalog():
    try:
        with CATALOG.open(encoding="utf-8") as handle:
            catalog = json.load(handle)
    except (OSError, ValueError) as exc:
        raise AdvisorError("Cannot read the bundled advice catalog: {}".format(exc)) from exc
    validate_catalog(catalog)
    return catalog


def validate_catalog(catalog):
    if not isinstance(catalog, dict) or catalog.get("version") != 1:
        raise AdvisorError("Unsupported advice catalog version.")
    phases = catalog.get("phases")
    actions = catalog.get("actions")
    if not isinstance(phases, dict) or set(phases) != {str(i) for i in range(1, 11)}:
        raise AdvisorError("The catalog must have phases 1 through 10.")
    if not isinstance(actions, list) or [item.get("id") for item in actions] != list(range(1, 101)):
        raise AdvisorError("The catalog must have exactly IDs 1 through 100 in order.")
    for key, phase in phases.items():
        if not isinstance(phase, dict) or set(phase) != set(LANGUAGES) or not all(phase.values()):
            raise AdvisorError("Phase {} must provide English and Chinese labels.".format(key))
    for action in actions:
        if action.get("phase") != (action["id"] - 1) // 10 + 1:
            raise AdvisorError("Action {} has an invalid phase.".format(action["id"]))
        for field in ("title", "action", "verify", "why"):
            value = action.get(field)
            if not isinstance(value, dict) or set(value) != set(LANGUAGES) or not all(
                isinstance(text, str) and text.strip() for text in value.values()
            ):
                raise AdvisorError("Action {} has invalid {} translations.".format(action["id"], field))
        prerequisites = action.get("prerequisites")
        if not isinstance(prerequisites, list) or any(
            type(item) is not int or not 1 <= item < action["id"] for item in prerequisites
        ) or len(prerequisites) != len(set(prerequisites)):
            raise AdvisorError("Action {} has invalid prerequisites.".format(action["id"]))


def state_path(value):
    if value:
        return Path(value).expanduser()
    env = os.environ.get("AI_SAFETY_STATE")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".copilot" / "everyday-aisafety-advisor" / "state.json"


def stamp():
    return datetime.now(timezone.utc).isoformat()


def fresh_state(day, language):
    return {
        "schema_version": SCHEMA_VERSION,
        "language": language or "en",
        "created_at": stamp(),
        "cycle": 1,
        "current_id": 1,
        "actions": {},
        "history": [],
        "last_resolution": None,
        "last_delivery_date": None,
        "last_check_in": None,
        "setup_date": day.isoformat(),
    }


def valid_date(value):
    if not isinstance(value, str):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def validate_state(state):
    if not isinstance(state, dict) or state.get("schema_version") != SCHEMA_VERSION:
        raise AdvisorError("Unsupported state schema. The file was not changed.")
    if state.get("language") not in LANGUAGES:
        raise AdvisorError("State has an invalid language. The file was not changed.")
    if type(state.get("cycle")) is not int or state["cycle"] < 1:
        raise AdvisorError("State has an invalid cycle. The file was not changed.")
    if type(state.get("current_id")) is not int or not 1 <= state["current_id"] <= 101:
        raise AdvisorError("State has an invalid current action. The file was not changed.")
    if not isinstance(state.get("actions"), dict) or not isinstance(state.get("history"), list):
        raise AdvisorError("State has invalid action history. The file was not changed.")
    if state.get("last_delivery_date") is not None and not valid_date(state["last_delivery_date"]):
        raise AdvisorError("State has an invalid delivery date. The file was not changed.")
    resolution = state.get("last_resolution")
    if resolution is not None and (
        not isinstance(resolution, dict) or not valid_date(resolution.get("date"))
        or resolution.get("status") not in ("completed", "waived")
        or type(resolution.get("id")) is not int or not 1 <= resolution["id"] <= 100
        or type(resolution.get("cycle")) is not int or resolution["cycle"] < 1
    ):
        raise AdvisorError("State has an invalid last resolution. The file was not changed.")
    for key, entry in state["actions"].items():
        if not key.isdigit() or not 1 <= int(key) <= 100 or not isinstance(entry, dict):
            raise AdvisorError("State has an invalid action entry. The file was not changed.")
        if entry.get("status") not in ("held", "completed", "waived"):
            raise AdvisorError("State has an invalid action status. The file was not changed.")
        if entry["status"] == "held" and int(key) != state["current_id"]:
            raise AdvisorError("A held action is not current. The file was not changed.")
        if entry["status"] in ("completed", "waived") and not valid_date(entry.get("date")):
            raise AdvisorError("State has an invalid resolution date. The file was not changed.")
    resolved = {int(key) for key, entry in state["actions"].items() if entry.get("status") in ("completed", "waived")}
    if resolved != set(range(1, state["current_id"])):
        raise AdvisorError("State has a gap in the ordered actions. The file was not changed.")
    return state


@contextmanager
def locked(path):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with path.with_name(path.name + ".lock").open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            if os.fstat(handle.fileno()).st_size == 0:
                handle.write(b"\0")
                handle.flush()
            handle.seek(0)
            for attempt in range(100):
                try:
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError:
                    if attempt == 99:
                        raise AdvisorError("Could not acquire the state lock after 10 seconds.")
                    time.sleep(0.1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if os.name == "nt":
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def load(path):
    if not path.exists():
        return None
    try:
        with path.open(encoding="utf-8") as handle:
            state = json.load(handle)
    except (OSError, ValueError) as exc:
        raise AdvisorError("Could not read state; it was not changed: {}".format(exc)) from exc
    return validate_state(state)


def save(path, state):
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
            temp = Path(handle.name)
            json.dump(state, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        if os.name != "nt":
            temp.chmod(0o600)
        os.replace(temp, path)
    except OSError as exc:
        raise AdvisorError("Could not save state: {}".format(exc)) from exc
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def require_state(path):
    state = load(path)
    if state is None:
        raise AdvisorError("State is not initialized; run start first. / 尚未初始化；请先运行 start。")
    return state


def safe_text(value):
    if not value or not value.strip() or len(value.strip()) > 300:
        raise AdvisorError("Supply 1–300 characters of minimal, non-sensitive evidence or a reason.")
    value = value.strip()
    if value.casefold() in EMPTY_EVIDENCE or value.casefold().rstrip(".!") in EMPTY_EVIDENCE:
        raise AdvisorError("A generic 'done' is not sufficient; provide the action's specific result without sensitive data.")
    for pattern in SECRET_PATTERNS:
        if re.search(pattern, value, re.IGNORECASE):
            raise AdvisorError("Possible secret or sensitive identifier detected; do not submit it. Nothing was saved.")
    return value


def action_summary(action, language):
    return {
        "id": action["id"],
        "phase": action["phase"],
        "title": localized(action["title"], language),
        "action": localized(action["action"], language),
        "verify": localized(action["verify"], language),
        "why": localized(action["why"], language),
        "prerequisites": action["prerequisites"],
    }


def counts(state):
    entries = state["actions"].values()
    return {
        "completed": sum(entry["status"] == "completed" for entry in entries),
        "waived": sum(entry["status"] == "waived" for entry in entries),
        "held": sum(entry["status"] == "held" for entry in entries),
    }


def status(state):
    current = state["actions"].get(str(state["current_id"]), {})
    return {
        "language": state["language"],
        "cycle": state["cycle"],
        "current_id": state["current_id"] if state["current_id"] <= 100 else None,
        "current_status": current.get("status", "not_started"),
        "last_check_in": state["last_check_in"],
        "last_resolution": state["last_resolution"],
        "counts": counts(state),
        "finished": state["current_id"] > 100,
    }


def current_action(state, action_id):
    if action_id is None:
        raise AdvisorError("Supply --id for the current action.")
    if type(action_id) is not int or not 1 <= action_id <= 100:
        raise AdvisorError("The action ID must be between 1 and 100.")
    if action_id != state["current_id"]:
        raise AdvisorError("Only current action {} may be changed.".format(state["current_id"] if state["current_id"] <= 100 else "none"))


def resolution_today(state, day):
    resolution = state.get("last_resolution")
    return resolution if resolution and resolution["date"] == day.isoformat() else None


def today(state, catalog, day):
    if state["current_id"] > 100:
        return {"kind": "finished", "status": status(state)}
    resolution = resolution_today(state, day)
    if resolution:
        return {
            "kind": "resolved_today",
            "status": status(state),
            "resolution": resolution,
            "next_action_id": state["current_id"],
            "message": "One action has already been resolved today. The next action is eligible on the next local date. / 今天已处理一项，下一项须等下一个本地日期。",
        }
    return {"kind": "action", "status": status(state), "action": action_summary(catalog["actions"][state["current_id"] - 1], state["language"])}


def render(catalog):
    for language in LANGUAGES:
        if language == "en":
            header = "# 100 AI Safety Actions\n\n**English** | [简体中文](advice.zh-CN.md)\n\n"
            header += "One action per local calendar day. IDs are ordered; an explicitly waived item is not a completion. Use the tracker to keep your place.\n\n"
            columns = "| ID | Action | What to do | Completion evidence | Why |\n| --- | --- | --- | --- | --- |\n"
        else:
            header = "# 100 项 AI 安全行动\n\n[English](advice.en.md) | **简体中文**\n\n"
            header += "每个本地日历日一项。编号有顺序；明确豁免不算完成。使用跟踪器保留进度。\n\n"
            columns = "| 编号 | 行动 | 如何做 | 完成证据 | 原因 |\n| --- | --- | --- | --- | --- |\n"
        for phase_id, phase in catalog["phases"].items():
            header += "## {} {}: {}\n\n".format(PHASES[language], phase_id, localized(phase, language))
            header += columns
            for action in catalog["actions"]:
                if str(action["phase"]) == phase_id:
                    values = [str(action["id"])] + [localized(action[field], language) for field in ("title", "action", "verify", "why")]
                    header += "| {} |\n".format(" | ".join(value.replace("|", "&#124;").replace("\n", " ") for value in values))
            header += "\n"
        (REFERENCES / ("advice.{}.md".format(language))).write_text(header, encoding="utf-8")


def report(payload):
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def main(argv=None, today_override=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", help="private state path; overrides AI_SAFETY_STATE")
    parser.add_argument("--lang", choices=LANGUAGES, help="en (default) or zh-CN")
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("start", "today", "status", "complete", "hold", "waive", "resume", "list", "restart-review", "render"):
        command_parser = sub.add_parser(command)
        command_parser.add_argument("--lang", choices=LANGUAGES, default=argparse.SUPPRESS, help=argparse.SUPPRESS)
        if command in ("complete", "hold", "waive"):
            command_parser.add_argument("--id", type=int, required=True)
        if command in ("complete", "hold", "waive"):
            command_parser.add_argument("--evidence" if command == "complete" else "--reason", required=True)
        if command == "complete":
            command_parser.add_argument("--proof", choices=("user-reported", "tool-verified"), default="user-reported")
            command_parser.add_argument("--tool", help="safe tool label; required for tool-verified")
        if command == "list":
            command_parser.add_argument("--id", type=int)
    args = parser.parse_args(argv)
    language = getattr(args, "lang", None)
    path = state_path(args.state)
    day = today_override if today_override is not None else date.today()
    try:
        catalog = read_catalog()
        if args.command == "render":
            render(catalog)
            report({"kind": "rendered", "languages": list(LANGUAGES), "actions": len(catalog["actions"])})
            return 0
        if args.command == "list":
            selected = catalog["actions"] if args.id is None else [item for item in catalog["actions"] if item["id"] == args.id]
            if args.id is not None and not selected:
                raise AdvisorError("Action ID must be between 1 and 100.")
            stored = load(path) if not language and path.exists() else None
            display_language = language or (stored["language"] if stored else "en")
            report({"kind": "catalog", "actions": [action_summary(item, display_language) for item in selected]})
            return 0
        with locked(path):
            if args.command == "start":
                state = load(path)
                if state is None:
                    state = fresh_state(day, language)
                    save(path, state)
                    report({"kind": "started", "status": status(state), "state": str(path)})
                else:
                    if language and state["language"] != language:
                        state["language"] = language
                        save(path, state)
                    report({"kind": "already_started", "status": status(state), "state": str(path)})
                return 0
            state = require_state(path)
            if language and state["language"] != language:
                state["language"] = language
                save(path, state)
            if args.command == "today":
                result = today(state, catalog, day)
                if result["kind"] == "action":
                    if state["last_delivery_date"] != day.isoformat():
                        state["last_delivery_date"] = day.isoformat()
                        state["last_check_in"] = stamp()
                        save(path, state)
                report(result)
            elif args.command == "status":
                report({"kind": "status", "status": status(state), "state": str(path)})
            elif args.command in ("complete", "hold", "waive"):
                current_action(state, args.id)
                if state["current_id"] <= 100 and resolution_today(state, day):
                    raise AdvisorError("A new action cannot be resolved on the same local date as a previous action.")
                if args.command == "complete" and args.proof == "tool-verified" and not args.tool:
                    raise AdvisorError("Tool-verified evidence requires --tool naming the authorized verification tool.")
                if args.command == "complete" and args.proof != "tool-verified" and args.tool:
                    raise AdvisorError("--tool is only allowed for tool-verified evidence.")
                value = safe_text(args.evidence if args.command == "complete" else args.reason)
                if args.command == "complete" and args.tool:
                    safe_text(args.tool)
                entry = {"status": "held" if args.command == "hold" else ("completed" if args.command == "complete" else "waived"), "date": day.isoformat(), "at": stamp()}
                if args.command == "complete":
                    entry.update({"evidence": value, "proof": args.proof})
                    if args.tool:
                        entry["tool"] = args.tool
                else:
                    entry["reason"] = value
                if args.command == "hold":
                    state["actions"][str(args.id)] = entry
                else:
                    state["actions"][str(args.id)] = entry
                    state["history"].append(dict(entry, id=args.id, cycle=state["cycle"]))
                    state["current_id"] += 1
                    state["last_resolution"] = {"id": args.id, "date": day.isoformat(), "status": entry["status"], "cycle": state["cycle"]}
                state["last_check_in"] = stamp()
                save(path, state)
                report({"kind": entry["status"], "status": status(state), "id": args.id})
            elif args.command == "resume":
                key = str(state["current_id"])
                if key not in state["actions"] or state["actions"][key].get("status") != "held":
                    raise AdvisorError("The current action is not held.")
                del state["actions"][key]
                state["last_check_in"] = stamp()
                save(path, state)
                report({"kind": "resumed", "status": status(state)})
            elif args.command == "restart-review":
                if state["current_id"] <= 100:
                    raise AdvisorError("A review cycle may only restart after all 100 items are completed or explicitly waived.")
                state["actions"] = {}
                state["cycle"] += 1
                state["current_id"] = 1
                state["last_delivery_date"] = None
                state["last_check_in"] = stamp()
                save(path, state)
                report({"kind": "review_restarted", "status": status(state)})
        return 0
    except (AdvisorError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
