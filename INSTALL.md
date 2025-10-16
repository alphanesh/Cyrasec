# Installation & Setup

## 1) Create a virtual environment
```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

## 2) Install Python dependencies
```bash
pip install -r requirements.txt
```

## 3) Install external tools (not bundled)
- **dirsearch** (GPL): install from its official repo.
- **nuclei** (MIT): install from official releases.

Ensure both tools are on your system PATH if you plan to use their integrations.

## 4) Run CYRASEC
```bash
python cyrasec.py
```

## Notes
- Scan output and large artifacts are ignored via `.gitignore`.
- Distribute compiled executables via **GitHub Releases**, not the repo.
