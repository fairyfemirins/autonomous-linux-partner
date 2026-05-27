#!/usr/bin/env python3
"""
Mock test for Autonomous Linux Software Partner
"""

import sys
from unittest.mock import patch
import subprocess

# Mock the subprocess.run function to avoid sudo prompts
def mock_run(command, check=True):
    print(f"🔹 Mock command: {' '.join(command)}")
    return subprocess.CompletedProcess(args=command, returncode=0)


@patch('subprocess.run', side_effect=mock_run)
def test_install_packages(mock_run):
    sys.path.append("..")  # Add parent directory to Python path
    from main import LinuxSoftwarePartner

    partner = LinuxSoftwarePartner()
    partner.distribution = "debian"  # Force Debian for testing
    partner.package_manager = "apt"

    success = partner.install_packages(["git", "curl"])
    print("✅ Test passed: install_packages" if success else "❌ Test failed: install_packages")


@patch('subprocess.run', side_effect=mock_run)
def test_cleanup(mock_run):
    sys.path.append("..")  # Add parent directory to Python path
    from main import LinuxSoftwarePartner

    partner = LinuxSoftwarePartner()
    partner.distribution = "debian"
    partner.package_manager = "apt"

    success = partner.cleanup()
    print("✅ Test passed: cleanup" if success else "❌ Test failed: cleanup")


if __name__ == "__main__":
    test_install_packages()
    test_cleanup()