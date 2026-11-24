<div align="center">
    <img src="assets/logo/logo.svg" alt="Morphulus Logo">
</div>
<br>
<div align="center">

![Version](https://img.shields.io/badge/Version-v26.11-06B6D4?style=flat&labelColor=0D1117)&nbsp;&nbsp;&nbsp;
![Python](https://img.shields.io/badge/Python-3.12%2B-06B6D4?style=flat&logo=python&logoColor=06B6D4&labelColor=0D1117)&nbsp;&nbsp;&nbsp;
![License](https://img.shields.io/badge/License-GPL--3.0-06B6D4?style=flat&labelColor=0D1117)&nbsp;&nbsp;&nbsp;
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-06B6D4?style=flat&labelColor=0D1117)
</div>

## **Introduction**
Morphulus is a modular command-line application written in Python, designed to discover, customize, obfuscate, and compile Python scripts.

It provides a workflow for configuring payload templates through dynamic placeholders, detecting dependencies, obfuscating source files with PyArmor, and compiling standalone executables with PyInstaller.

#### Supported Operating Systems:
* `Debian 12+`
* `Windows 10+`

#### Requirements:
* `Python 3.12+`

#### Overview
[View Application Screenshots](assets/img/)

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
├── assets/
│   ├── img/
│   │   ├── branding.png                 # Application startup screen
│   │   ├── build-result.png             # Payload build process output screen
│   │   ├── main-menu.png                # Application main menu screen
│   │   └── preparation-menu.png         # Application preparation menu screen
│   └── logo/
│       ├── logo.ico                     # Application icon in ICO format
│       ├── logo.png                     # Application logo in PNG format
│       └── logo.svg                     # Application logo in SVG format
├── src/
│   ├── config/                          # Application configuration
│   │   ├── constants.py                 # Application-wide constants
│   │   ├── environments.py              # Environment and system configuration
│   │   └── styles.py                    # Console styles and formatting definitions
│   ├── engine/                          # Core application logic
│   │   ├── builder.py                   # Payload processing
│   │   ├── explorer.py                  # Payload discovery and exploration
│   │   ├── orchestrator.py              # Workflow coordination and execution
│   │   ├── parser.py                    # Payload parsing and metadata extraction
│   │   └── renderer.py                  # Terminal interface rendering
│   ├── exception/                       # Custom exception definitions
│   │   └── errors.py                    # Application-specific error classes
│   ├── payloads/                        # Payload templates
│   ├── util/                            # Shared utility modules
│   │   ├── console.py                   # Console output and interaction utilities
│   │   ├── decorators.py                # Reusable function decorators
│   │   ├── dependencies.py              # Dependency detection and management
│   │   └── types.py                     # Shared type variables and aliases
│   └── Morphulus.py                     # Application entry point
├── tests/
│   ├── integration/
│   │   ├── test_build_workflow.py       # Payload build workflow tests
│   │   └── test_inspection_workflow.py  # Payload inspection workflow tests
│   ├── unit/
│   │   ├── config/
│   │   │   └── test_environments.py     # Environment configuration tests
│   │   ├── engine/
│   │   │   ├── test_builder.py          # Tests for payload construction
│   │   │   ├── test_explorer.py         # Tests for payload discovery
│   │   │   ├── test_parser.py           # Tests for payload metadata parsing
│   │   │   └── test_renderer.py         # Tests for terminal output rendering
│   │   └── util/
│   │       ├── test_decorators.py       # Decorator utility tests
│   │       └── test_dependencies.py     # Dependency management tests
│   └── conftest.py    
├── .editorconfig                        # Editor configuration
├── .flake8                              # Flake8 configuration
├── .gitattributes                       # Git attribute definitions
├── .gitignore                           # Git ignore rules
├── CONTRIBUTING.md                      # Contribution guidelines
├── LICENSE                              # Project license
├── Makefile                             # Development and maintenance commands
├── pytest.ini                           # Pytest configuration
├── README.md                            # Project documentation
├── requirements-dev.txt                 # Development dependencies
└── requirements.txt                     # Runtime dependencies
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
pip install -r requirements.txt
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

## **Contributing**

Contributions to Morphulus are welcome, including bug reports, feature suggestions, code improvements, and documentation updates.

Before contributing, please review the [Contributing Guidelines](CONTRIBUTING.md), which outline the development standards, testing requirements, commit conventions, and contribution process.

For bug reports, feature suggestions, and security concerns, refer to the relevant reporting guidelines.

## **Security & Legal Notice**
> [!WARNING]
> For your own privacy and security, **only download Morphulus from this official GitHub repository.** Never download or execute copies obtained from third-party websites, file-sharing platforms, or other unofficial sources.

> [!IMPORTANT]
> Morphulus is intended strictly for **educational and authorized research** purposes. Users are solely responsible for ensuring that their use of the tool complies with all applicable laws and regulations.

## **Authors**

- [@AtahanPoyraz](https://github.com/AtahanPoyraz)

## **License**

This project is licensed under the [GNU General Public License v3.0](LICENSE).