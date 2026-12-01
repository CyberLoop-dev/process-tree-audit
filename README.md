<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0369a1&height=180&section=header&text=process-tree-audit&fontSize=38&fontColor=ffffff&animation=fadeIn" alt="Animated wave header"/></p>
<p align="center"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=900&color=14B8A6&center=true&vCenter=true&width=720&lines=Map+process+parent-child+trees;Inspect+without+stopping+anything" alt="Animated typing title"/></p>
<p align="center"><img src="https://img.shields.io/github/license/CyberLoop-dev/process-tree-audit" alt="License"/> <img src="https://img.shields.io/github/languages/top/CyberLoop-dev/process-tree-audit" alt="Language"/> <img src="https://img.shields.io/github/stars/CyberLoop-dev/process-tree-audit?style=flat" alt="Stars"/> <img src="https://img.shields.io/github/last-commit/CyberLoop-dev/process-tree-audit" alt="Last commit"/></p>
<p align="center"><img src="assets/mark.svg" width="112" alt="Project mark"/></p>

# 🧭 Overview
A read-only cross-platform Python CLI that displays process parent-child relationships, PIDs, usernames, and resident memory without terminating processes. It is an inspection utility only: it does not send signals, change priorities, read command-line arguments, or modify process state.

# ✨ Features
- 🌳 Builds a parent-child process tree from a single process snapshot
- 🧾 Shows PID, parent PID, process name, username, and resident memory
- 🎯 Supports focusing the view on one PID and its descendants
- 📄 Offers readable tree output or JSON
- 🛡️ Handles processes that disappear or deny access during inspection

# 🎬 Demo
```bash
process-tree-audit
process-tree-audit --pid 1234
process-tree-audit --json
```
The sample PID is illustrative; use a PID that exists on your system. No hosted demo is provided.

# 🚀 Quick Start
Requires Python 3.10+.
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e .
process-tree-audit
```
Some process details may be unavailable without elevated permissions. The tool continues with fields it can read.

# 🧰 Tech Stack
- 🐍 Python 3.10+
- 📦 psutil for cross-platform process metadata
- 🛡️ Read-only process inspection

# 🗂️ Folder Structure
```text
src/process_tree_audit/  snapshot, tree builder, CLI
tests/                   tree and filtering tests
assets/                  custom SVG mark
```

# 🗺️ Roadmap
- [ ] Add optional sorting by resident memory
- [ ] Export a compact Graphviz DOT tree
- [ ] Add process start-time display

# 🤝 Contributing
Issues and pull requests are welcome. Keep the tool read-only and avoid exposing command-line arguments or environment contents.

# 📄 License
MIT License. See [LICENSE](LICENSE).

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:0369a1,100:111827&height=100&section=footer" alt="Animated wave footer"/></p>
