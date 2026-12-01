from __future__ import annotations

import psutil


def snapshot_processes() -> dict[int, dict]:
    result = {}
    attrs = ["pid", "ppid", "name", "username", "memory_info"]
    for proc in psutil.process_iter(attrs=attrs):
        try:
            info = proc.info
            memory = info.get("memory_info")
            result[int(info["pid"])] = {
                "pid": int(info["pid"]),
                "ppid": int(info.get("ppid") or 0),
                "name": info.get("name") or "unknown",
                "username": info.get("username") or "unavailable",
                "rss_bytes": int(memory.rss) if memory else None,
            }
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess, TypeError, ValueError):
            continue
    return result


def build_tree(processes: dict[int, dict], root_pid: int | None = None) -> list[dict]:
    children = {}
    for item in processes.values():
        children.setdefault(item["ppid"], []).append(item["pid"])
    for values in children.values():
        values.sort()
    if root_pid is not None:
        if root_pid not in processes:
            raise ValueError(f"PID {root_pid} is not visible in the process snapshot")
        roots = [root_pid]
    else:
        roots = sorted(pid for pid, item in processes.items() if item["ppid"] not in processes)

    def visit(pid: int, seen: set[int]) -> dict:
        item = dict(processes[pid])
        if pid in seen:
            item["children"] = []
            item["cycle_detected"] = True
            return item
        next_seen = seen | {pid}
        item["children"] = [visit(child, next_seen) for child in children.get(pid, []) if child in processes]
        return item

    return [visit(pid, set()) for pid in roots]
