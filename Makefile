
.PHONY: help run test test-unit test-integration install install-dev uninstall clean reinstall info

# Configuration
PYTHON ?= python
PIP := $(PYTHON) -m pip
PYTEST := $(PYTHON) -m pytest

# Display available commands
help:
	@echo "Morphulus - Available commands:"
	@echo ""
	@echo "  run              Run Morphulus"
	@echo "  test             Run all tests"
	@echo "  test-unit        Run unit tests"
	@echo "  test-integration Run integration tests"
	@echo "  install          Install project dependencies"
	@echo "  install-dev      Install development dependencies"
	@echo "  uninstall        Uninstall project dependencies"
	@echo "  clean            Remove generated files"
	@echo "  reinstall        Reinstall project dependencies"
	@echo "  info             Display Python and pip versions"
	@echo "  help             Display this help message"

# Application
run:
	@echo "Starting Morphulus..."
	$(PYTHON) src/Morphulus.py

# Testing
test:
	@echo "Running all tests..."
	$(PYTEST) -v

test-unit:
	@echo "Running unit tests..."
	$(PYTEST) -v tests/unit

test-integration:
	@echo "Running integration tests..."
	$(PYTEST) -v tests/integration

# Dependencies
install:
	@echo "Installing project dependencies..."
	$(PIP) install -r requirements.txt

install-dev:
	@echo "Installing development dependencies..."
	$(PIP) install -r requirements-dev.txt

uninstall:
	@echo "Uninstalling project dependencies..."
	$(PIP) uninstall -r requirements.txt -y
	$(PIP) uninstall -r requirements-dev.txt -y

reinstall:
	@$(MAKE) clean
	@$(MAKE) uninstall
	@$(MAKE) install

# Cleanup
clean:
	@echo "Cleaning generated files..."
	$(PYTHON) -c "import pathlib, shutil; root = pathlib.Path('.'); [shutil.rmtree(p) for p in root.rglob('__pycache__')]; [p.unlink() for pattern in ('*.pyc', '*.log') for p in root.rglob(pattern)]; [shutil.rmtree(p) for p in map(pathlib.Path, ('build', 'dist', '.pytest_cache', 'htmlcov')) if p.exists()]; pathlib.Path('.coverage').unlink(missing_ok=True)"

# System information
info:
	@echo "Python version:"
	$(PYTHON) --version
	@echo ""
	@echo "pip version:"
	$(PIP) --version
