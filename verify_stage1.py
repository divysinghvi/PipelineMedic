#!/usr/bin/env python3
"""Verification script for Stage 1 PipelineMedic setup."""

import sys
from pathlib import Path


def check_imports():
    """Verify all modules can be imported."""
    print("✓ Checking imports...")
    try:
        from pipeline_medic import cli
        from pipeline_medic.core import config, orchestrator, constants
        from pipeline_medic.jenkins import api, parser
        from pipeline_medic.cline import driver, prompt_builder
        from pipeline_medic.repro import reproducer
        from pipeline_medic.gitops import repo, pr
        from pipeline_medic.utils import logger, shell, fs
        print("  ✓ All imports successful")
        return True
    except ImportError as e:
        print(f"  ✗ Import failed: {e}")
        return False


def check_file_structure():
    """Verify all required files exist."""
    print("✓ Checking file structure...")
    required_files = [
        "pipeline_medic/__init__.py",
        "pipeline_medic/cli.py",
        "pipeline_medic/core/__init__.py",
        "pipeline_medic/core/config.py",
        "pipeline_medic/core/constants.py",
        "pipeline_medic/core/orchestrator.py",
        "pipeline_medic/jenkins/__init__.py",
        "pipeline_medic/jenkins/api.py",
        "pipeline_medic/jenkins/parser.py",
        "pipeline_medic/cline/__init__.py",
        "pipeline_medic/cline/driver.py",
        "pipeline_medic/cline/prompt_builder.py",
        "pipeline_medic/repro/__init__.py",
        "pipeline_medic/repro/reproducer.py",
        "pipeline_medic/gitops/__init__.py",
        "pipeline_medic/gitops/repo.py",
        "pipeline_medic/gitops/pr.py",
        "pipeline_medic/utils/__init__.py",
        "pipeline_medic/utils/logger.py",
        "pipeline_medic/utils/shell.py",
        "pipeline_medic/utils/fs.py",
        "tests/__init__.py",
        "tests/test_sample.py",
        "pyproject.toml",
        "setup.cfg",
        "README.md",
        "LICENSE",
        ".gitignore",
        ".pipemedic.json.example",
    ]
    
    missing = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing.append(file_path)
    
    if missing:
        print(f"  ✗ Missing files: {', '.join(missing)}")
        return False
    else:
        print(f"  ✓ All {len(required_files)} required files present")
        return True


def check_utilities():
    """Verify utility functions work."""
    print("✓ Checking utilities...")
    try:
        from pipeline_medic.utils import logger, shell
        
        # Test shell utility
        returncode, stdout, stderr = shell.run("echo 'test'")
        if returncode != 0 or "test" not in stdout:
            print("  ✗ Shell utility failed")
            return False
        
        # Logger functions exist and are callable
        assert callable(logger.info)
        assert callable(logger.warn)
        assert callable(logger.error)
        assert callable(logger.banner)
        
        print("  ✓ All utilities working")
        return True
    except Exception as e:
        print(f"  ✗ Utility check failed: {e}")
        return False


def check_config_loader():
    """Verify config loader works."""
    print("✓ Checking config loader...")
    try:
        from pipeline_medic.core.config import load_config, PipelineMedicConfig
        
        # Check that FileNotFoundError is raised for missing config
        try:
            load_config("nonexistent.json")
            print("  ✗ Config loader should raise FileNotFoundError")
            return False
        except FileNotFoundError:
            pass  # Expected
        
        # Check with example config if it exists
        if Path(".pipemedic.json").exists():
            config = load_config()
            assert hasattr(config, "jenkins_url")
            assert hasattr(config, "github_token")
            print("  ✓ Config loader working")
        else:
            print("  ✓ Config loader structure valid (no config file to test)")
        
        return True
    except Exception as e:
        print(f"  ✗ Config loader check failed: {e}")
        return False


def main():
    """Run all verification checks."""
    print("=" * 60)
    print("PipelineMedic Stage 1 Verification")
    print("=" * 60)
    print()
    
    checks = [
        check_file_structure(),
        check_imports(),
        check_utilities(),
        check_config_loader(),
    ]
    
    print()
    print("=" * 60)
    if all(checks):
        print("✓ ALL CHECKS PASSED - Stage 1 Complete!")
        print("=" * 60)
        return 0
    else:
        print("✗ Some checks failed")
        print("=" * 60)
        return 1


if __name__ == "__main__":
    sys.exit(main())
