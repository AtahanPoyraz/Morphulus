
.PHONY: help install uninstall clean reinstall info run

PYTHON ?= python3
PIP := $(PYTHON) -m pip

# Display available commands
help:
	@echo "Morphulus - Available commands:"
	@echo ""
	@echo "  install    Install project dependencies"
	@echo "  uninstall  Uninstall project dependencies"
	@echo "  clean      Remove generated files and build directories"
	@echo "  reinstall  Clean and reinstall dependencies"
	@echo "  info       Display Python and pip versions"
	@echo "  help       Display this help message"

# Run Morphulus
run:
	@echo "Starting Morphulus..."
	$(PYTHON) src/Morphulus.py

# Install project dependencies
install:
	@echo "Installing project dependencies..."
	$(PIP) install -r src/requirements.txt

# Uninstall project dependencies
uninstall:
	@echo "Uninstalling project dependencies..."
	$(PIP) uninstall -r src/requirements.txt -y

# Remove generated files and directories
clean:
	@echo "Cleaning generated files..."
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	find . -type f \( -name "*.pyc" -o -name "*.log" \) -delete
	rm -rf build/ dist/

# Reinstall project dependencies
reinstall: clean uninstall install
	@echo "Dependencies reinstalled successfully."

# Display system information
info:
	@echo "Python version:"
	$(PYTHON) --version
	@echo ""
	@echo "pip version:"
	$(PIP) --version
