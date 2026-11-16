# **Morphulus**

[![Version](https://img.shields.io/badge/Morphulus-v26.11-7C3AED?style=for-the-badge&logo=github&logoColor=white&labelColor=0D1117)](https://github.com/AtahanPoyraz/Morphulus/releases)
[![Python](https://img.shields.io/badge/Python-3.12%2B-6D28D9?style=for-the-badge&logo=python&logoColor=white&labelColor=0D1117)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-GPL--3.0-5B21B6?style=for-the-badge&logo=gnu&logoColor=white&labelColor=0D1117)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%C2%B7%20Windows-4C1D95?style=for-the-badge&logo=linux&logoColor=white&labelColor=0D1117)](https://github.com/AtahanPoyraz/Morphulus)

## **Introduction**
Morphulus is a modular command-line application written in Python, designed to discover, customize, obfuscate, and compile Python payloads.

It provides a workflow for configuring payload templates through dynamic placeholders, detecting dependencies, obfuscating source files with PyArmor, and compiling standalone executables with PyInstaller.

#### Supported Operating Systems:
* `Debian 12+`
* `Windows 10+`

#### Requirements:
* `Python 3.12+`

## **Core Functionalities**

### Payload Discovery
Morphulus automatically discovers payload files stored in the `payloads/` directory.

- **Payload Detection:** Identifies files with the `.payload` extension.
- **Description Extraction:** Extracts descriptive comments beginning with `#//` and displays them in the terminal.
- **Placeholder Extraction:** Detects unique placeholders defined in `${VARIABLE_NAME}` format.
- **Dependency Detection:** Analyzes Python import statements to identify required packages.

### Dynamic Payload Configuration
Morphulus allows users to customize payload templates by providing values for their predefined placeholders.

- **Variable Management:** Extracts unique placeholders and makes them available for configuration.
- **Value Assignment:** Supports user-provided values and predefined configuration values.
- **Payload Generation:** Replaces placeholders with their assigned values and generates a Python source file.
- **Output Management:** Saves generated files under the `dist/` directory.

### Source Code Obfuscation
Morphulus integrates PyArmor to obfuscate generated Python source files.

- **PyArmor Integration:** Executes the PyArmor command-line tool to process generated source files.
- **Obfuscation Output:** Stores obfuscated files separately from the original generated source.
- **Error Handling:** Stops the workflow and reports errors when obfuscation fails.

### Executable Compilation
Morphulus uses PyInstaller to compile obfuscated Python files into standalone executables.

- **PyInstaller Integration:** Builds executables using the detected dependencies.
- **Standalone Executables:** Packages the Python application and its required dependencies.
- **Build Output:** Stores compiled executables under the `dist/` directory.
- **Build Error Handling:** Reports compilation errors and prevents unsuccessful builds from being treated as completed.

## **Project Structure**
```text
Morphulus/
├── src/
│   ├── config/                  # Application configuration
│   │   ├── constants.py         # Application-wide constants
│   │   ├── environments.py      # Environment and system configuration
│   │   └── styles.py            # Console styles and formatting definitions
│   ├── engine/                  # Core application logic
│   │   ├── builder.py           # Payload creation, obfuscation, and compilation
│   │   ├── explorer.py          # Payload discovery and exploration
│   │   ├── orchestrator.py      # Workflow coordination and execution
│   │   ├── parser.py            # Payload parsing and metadata extraction
│   │   └── renderer.py          # Terminal interface rendering
│   ├── exception/               # Custom exception definitions
│   │   └── errors.py            # Application-specific error classes
│   ├── payloads/                # Payload templates
│   ├── util/                    # Shared utility modules
│   │   ├── console.py           # Console output and interaction utilities
│   │   ├── decorators.py        # Reusable function decorators
│   │   └── dependencies.py      # Dependency detection and management
│   ├── .flake8                  # Flake8 configuration
│   ├── Morphulus.py             # Application entry point
│   ├── requirements-dev.txt     # Development dependencies
│   └── requirements.txt         # Runtime dependencies
├── .editorconfig                # Editor configuration
├── .gitattributes               # Git attribute definitions
├── .gitignore                   # Git ignore rules
├── LICENSE                      # Project license
├── Makefile                     # Development and maintenance commands
└── README.md                    # Project documentation
```

## **Installation & Setup**

### 1. Clone the Repository
```bash
git clone https://github.com/AtahanPoyraz/Morphulus.git
cd Morphulus
```

### 2. Install Dependencies
Install the required dependencies using either `make` or `pip`.

#### Using make:
```bash
make install
```

#### Using pip:
```bash
pip install -r src/requirements.txt
```

### 3. Run Morphulus
Run Morphulus using either `make` or `python`.

#### Using make:
```bash
make run
```

#### Using python:
```bash
python src/Morphulus.py
```

## **Summary**

**Important:** Morphulus is intended for educational and authorized research purposes only. Users are solely responsible for ensuring that their use of the tool complies with applicable laws and regulations.

## **Authors**

- [@AtahanPoyraz](https://github.com/AtahanPoyraz)

## **License**

This project is licensed under the [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html).