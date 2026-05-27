# Autonomous Linux Software Partner

An autonomous CLI tool to manage Linux software with zero human intervention.

## Features
- **Detects Linux distribution** (Debian, Fedora, Arch).
- **Bulk installs packages** with dependency resolution.
- **Cleans up unused packages** to free up disk space.
- **Self-heals broken dependencies** automatically.

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
# Install packages
python3 main.py install git curl python3

# Clean up unused packages
python3 main.py cleanup

# Fix broken dependencies
python3 main.py fix
```

## Technical Architecture
- **Language:** Python 3.11+
- **Package Managers Supported:** `apt`, `dnf`, `pacman`
- **Autonomy:** Zero human intervention required for routine tasks.

## License
MIT## Note
This repository is published under `fairyfemirins` due to GitHub namespace restrictions. A transfer to `femirins` is pending.

To request a transfer:
1. Open an issue in this repository.
2. Contact `@femirins` on GitHub.

## Manual Transfer Process
1. Navigate to: [https://github.com/fairyfemirins/autonomous-linux-partner/settings](https://github.com/fairyfemirins/autonomous-linux-partner/settings)
2. Under "Danger Zone", select "Transfer ownership".
3. Enter the target namespace (`femirins`) and confirm.

## Setup
```bash
git clone https://github.com/fairyfemirins/autonomous-linux-partner.git
cd autonomous-linux-partner
```