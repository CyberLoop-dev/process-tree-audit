from process_tree_audit.core import build_tree


def test_builds_parent_child_tree():
    data = {
        1: {"pid": 1, "ppid": 0, "name": "init", "username": "u", "rss_bytes": 1},
        2: {"pid": 2, "ppid": 1, "name": "worker", "username": "u", "rss_bytes": 2},
    }
    result = build_tree(data)
    assert result[0]["pid"] == 1
    assert result[0]["children"][0]["pid"] == 2
