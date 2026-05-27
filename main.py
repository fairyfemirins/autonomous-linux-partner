#!/usr/bin/env python3
"""
Autonomous Linux Software Partner

A CLI tool to autonomously manage Linux software:
- Detects the Linux distribution (Debian, Fedora, Arch).
- Bulk installs packages with dependency resolution.
- Cleans up unused packages.
- Self-heals broken dependencies.

Usage:
  python3 main.py install git curl python3
  python3 main.py cleanup
"""

import os
import subprocess
import sys
from typing import List, Optional


class LinuxSoftwarePartner:
    """Autonomous Linux software management."""

    def __init__(self):
        self.distribution = self.detect_distribution()
        self.package_manager = self.get_package_manager()

    def detect_distribution(self) -> str:
        """Detect the Linux distribution."""
        if os.path.exists("/etc/os-release"):
            with open("/etc/os-release", "r") as f:
                for line in f:
                    if line.startswith("ID="):
                        return line.split("=")[1].strip().strip('"')
        return "unknown"

    def get_package_manager(self) -> Optional[str]:
        """Map distribution to package manager."""
        if self.distribution in ["debian", "ubuntu"]:
            return "apt"
        elif self.distribution in ["fedora", "rhel"]:
            return "dnf"
        elif self.distribution == "arch":
            return "pacman"
        return None

    def run_command(self, command: List[str]) -> bool:
        """Run a shell command."""
        try:
            subprocess.run(command, check=True)
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Error: {e}")
            return False

    def install_packages(self, packages: List[str]) -> bool:
        """Install packages autonomously."""
        if not self.package_manager:
            print("❌ Unsupported distribution.")
            return False

        if self.package_manager == "apt":
            return self.run_command(["sudo", "apt", "update"]) and self.run_command(
                ["sudo", "apt", "install", "-y"] + packages
            )
        elif self.package_manager == "dnf":
            return self.run_command(["sudo", "dnf", "install", "-y"] + packages)
        elif self.package_manager == "pacman":
            return self.run_command(["sudo", "pacman", "-Sy", "--noconfirm"] + packages)
        return False

    def cleanup(self) -> bool:
        """Clean up unused packages."""
        if not self.package_manager:
            print("❌ Unsupported distribution.")
            return False

        if self.package_manager == "apt":
            return self.run_command(["sudo", "apt", "autoremove", "-y"])
        elif self.package_manager == "dnf":
            return self.run_command(["sudo", "dnf", "autoremove", "-y"])
        elif self.package_manager == "pacman":
            return self.run_command(["sudo", "pacman", "-Rns", "$(pacman -Qdtq)"])
        return False

    def fix_broken(self) -> bool:
        """Fix broken dependencies."""
        if not self.package_manager:
            print("❌ Unsupported distribution.")
            return False

        if self.package_manager == "apt":
            return self.run_command(["sudo", "apt", "--fix-broken", "install"])
        elif self.package_manager == "dnf":
            return self.run_command(["sudo", "dnf", "check"])
        elif self.package_manager == "pacman":
            return self.run_command(["sudo", "pacman", "-Syu"])
        return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py [install|cleanup|fix] [packages...]")
        sys.exit(1)

    partner = LinuxSoftwarePartner()
    command = sys.argv[1]

    if command == "install" and len(sys.argv) > 2:
        packages = sys.argv[2:]
        success = partner.install_packages(packages)
        print("✅ Installation complete." if success else "❌ Installation failed.")
    elif command == "cleanup":
        success = partner.cleanup()
        print("✅ Cleanup complete." if success else "❌ Cleanup failed.")
    elif command == "fix":
        success = partner.fix_broken()
        print("✅ Fix complete." if success else "❌ Fix failed.")
    else:
        print("❌ Invalid command.")
        sys.exit(1)


if __name__ == "__main__":
    main()