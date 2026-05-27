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
MIT