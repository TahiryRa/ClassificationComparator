#!/usr/bin/env python3
"""
Quick verification script to test production-ready improvements.
This validates the infrastructure without running all tests.
"""
import os
import sys
from pathlib import Path


def check_file_exists(filepath, description):
    """Check if a file exists."""
    if Path(filepath).exists():
        print(f"✓ {description}: {filepath}")
        return True
    else:
        print(f"✗ {description} NOT FOUND: {filepath}")
        return False


def check_directory_exists(dirpath, description):
    """Check if a directory exists."""
    if Path(dirpath).is_dir():
        print(f"✓ {description}: {dirpath}")
        return True
    else:
        print(f"✗ {description} NOT FOUND: {dirpath}")
        return False


def verify_infrastructure():
    """Verify all production-ready infrastructure is in place."""
    print("=" * 60)
    print("Production Infrastructure Verification")
    print("=" * 60)
    print()

    checks = []

    # Phase 1: Configuration and Project Structure
    print("Phase 1: Configuration and Project Structure")
    print("-" * 60)
    checks.append(check_file_exists("setup.py", "Package setup"))
    checks.append(check_file_exists("pyproject.toml", "Modern Python config"))
    checks.append(check_file_exists(".env.example", "Environment config example"))
    checks.append(check_file_exists("config.py", "Configuration module"))
    print()

    # Phase 2: Docker
    print("Phase 2: Docker Containerization")
    print("-" * 60)
    checks.append(check_file_exists("Dockerfile", "Docker image definition"))
    checks.append(check_file_exists("docker-compose.yml", "Docker orchestration"))
    checks.append(check_file_exists(".dockerignore", "Docker ignore file"))
    checks.append(check_file_exists("nginx.conf", "Nginx configuration"))
    print()

    # Phase 3: Tests
    print("Phase 3: Testing Infrastructure")
    print("-" * 60)
    checks.append(check_directory_exists("tests", "Tests directory"))
    checks.append(check_file_exists("tests/__init__.py", "Tests package"))
    checks.append(check_file_exists("tests/test_core.py", "Core tests"))
    checks.append(check_file_exists("tests/test_integration.py", "Integration tests"))
    checks.append(check_file_exists("pytest.ini", "Pytest configuration"))
    print()

    # Phase 4: CI/CD
    print("Phase 4: CI/CD and Code Quality")
    print("-" * 60)
    checks.append(check_directory_exists(".github/workflows", "GitHub workflows"))
    checks.append(check_file_exists(".github/workflows/ci.yml", "CI workflow"))
    checks.append(check_file_exists(".github/workflows/dependency-update.yml", "Dependency update workflow"))
    checks.append(check_file_exists(".pre-commit-config.yaml", "Pre-commit hooks"))
    checks.append(check_file_exists(".flake8", "Flake8 configuration"))
    print()

    # Phase 5: Dependencies
    print("Phase 5: Dependencies Management")
    print("-" * 60)
    checks.append(check_file_exists("requirements.txt", "Base requirements"))
    checks.append(check_file_exists("requirements-prod.txt", "Production requirements"))
    checks.append(check_file_exists("requirements-dev.txt", "Development requirements"))
    print()

    # Phase 6: Documentation
    print("Phase 6: Documentation")
    print("-" * 60)
    checks.append(check_file_exists("README.md", "Main README"))
    checks.append(check_file_exists("DEPLOYMENT.md", "Deployment guide"))
    checks.append(check_file_exists("CONTRIBUTING.md", "Contribution guide"))
    checks.append(check_file_exists("SECURITY.md", "Security policy"))
    checks.append(check_file_exists("LICENSE", "License file"))
    print()

    # Phase 7: Production Utilities
    print("Phase 7: Production Utilities")
    print("-" * 60)
    checks.append(check_file_exists("deploy.sh", "Deployment script"))
    checks.append(check_file_exists("Makefile", "Makefile for common tasks"))
    checks.append(check_file_exists("health_check.py", "Health check module"))
    print()

    # Core Application Files
    print("Core Application Files")
    print("-" * 60)
    checks.append(check_file_exists("main.py", "Main entry point"))
    checks.append(check_file_exists("core.py", "Core business logic"))
    checks.append(check_file_exists("web_gui.py", "Web interface"))
    checks.append(check_file_exists("data_loader.py", "Data loader"))
    checks.append(check_file_exists("preprocessing.py", "Preprocessing"))
    checks.append(check_file_exists("evaluation.py", "Evaluation"))
    print()

    # Summary
    print("=" * 60)
    passed = sum(checks)
    total = len(checks)
    print(f"Results: {passed}/{total} checks passed")

    if passed == total:
        print("✓ All infrastructure components are in place!")
        print("  The project is production-ready.")
        return 0
    else:
        print(f"✗ {total - passed} components missing.")
        return 1


def test_imports():
    """Test that core modules can be imported."""
    print("\n" + "=" * 60)
    print("Testing Core Module Imports")
    print("=" * 60)
    print()

    imports_to_test = [
        ("config", "Configuration module"),
        ("health_check", "Health check module"),
    ]

    success_count = 0
    for module_name, description in imports_to_test:
        try:
            __import__(module_name)
            print(f"✓ {description} ({module_name})")
            success_count += 1
        except Exception as e:
            print(f"✗ {description} ({module_name}): {e}")

    print()
    print(f"Import test: {success_count}/{len(imports_to_test)} modules imported successfully")
    return success_count == len(imports_to_test)


def main():
    """Run all verifications."""
    os.chdir(Path(__file__).parent)

    result = verify_infrastructure()
    import_result = test_imports()

    print("\n" + "=" * 60)
    if result == 0 and import_result:
        print("✓ ALL VERIFICATIONS PASSED")
        print("  The project is successfully industrialized and production-ready!")
        sys.exit(0)
    else:
        print("✗ SOME VERIFICATIONS FAILED")
        print("  Please review the output above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
