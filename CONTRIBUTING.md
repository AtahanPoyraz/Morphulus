# **Contributing to Morvulus**

Contributions that help expand and improve the Morvulus payload collection are particularly valuable. Contributions are welcome in all areas of the project, including payload development, code, tests, and documentation.

> **Note:** For setup and installation instructions, see the [Installation & Setup](README.md#installation--setup) section of the README.

## **Development Guidelines**

Please follow these guidelines when contributing:

- Keep the code clean, readable, and maintainable.
- Follow the existing project structure and coding conventions.
- Use meaningful names for variables, functions, and classes.
- Add docstrings where they improve code clarity.
- Keep functions focused and avoid unnecessary complexity.
- Handle errors appropriately using the existing exception structure.
- Avoid introducing unnecessary dependencies.
- Test new features and payloads before submitting changes.

### Code Quality

Please maintain the project's code quality standards when submitting changes.

- Follow the existing formatting and linting conventions.
- Avoid introducing unused imports, variables, or unnecessary code.
- Keep changes consistent with the existing architecture.
- Ensure that your code does not introduce new linting issues.

### Payload Contribution Guidelines

When contributing new payloads or modifying existing ones, please follow these guidelines:

- Place payload files in the appropriate directory under `src/payloads/`.
- Use descriptive names for payload files and directories.
- Include a clear description of each payload.
- Document all required placeholders and dependencies.
- Ensure that all non-standard Python libraries used by the payload are listed in `requirements.txt`.
- Do not add Python standard library modules to `requirements.txt`.
- Avoid hardcoded environment-specific values.
- Verify that payloads work as expected before submitting them.
- Ensure that contributed payloads are safe and intended for authorized use only.

## **Testing**

Morvulus uses `pytest` for automated testing.

Before submitting your changes, run the test suite using either `make` or `python`.

#### Using make:
```bash
make test
```

#### Using python:
```bash
pytest -v
```

Make sure all existing tests pass.

When adding new functionality or fixing a bug, include relevant tests whenever possible.

## **Commit Guidelines**

Use clear, concise, and descriptive commit messages that summarize the purpose of each change.

Morvulus follows the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) specification. Use the following prefixes:

#### Commit Types

- **`feat`** — Introduces a new feature or capability.
- **`fix`** — Fixes a bug or unexpected behavior.
- **`docs`** — Adds or updates documentation.
- **`refactor`** — Improves code structure without changing functionality.
- **`test`** — Adds or updates automated tests.
- **`style`** — Applies formatting or style changes without affecting functionality.
- **`chore`** — Handles maintenance tasks, configuration changes, or dependency updates.

#### Submitting Changes

1. Fork the repository.
2. Create a new branch for your changes.
3. Implement your changes and add tests where appropriate.
4. Run the test suite and verify that everything works.
5. Commit your changes with a descriptive message.
6. Push your branch to your fork.
7. Open a Pull Request against the `main` branch.

## **Reporting Guidelines**

### Bug Reports

If you encounter a bug or unexpected behavior, please open a [GitHub Issue](https://github.com/AtahanPoyraz/Morvulus/issues).

When reporting a bug, include:

- A clear description of the problem.
- Steps to reproduce the issue.
- Expected and actual behavior.
- Relevant error messages or screenshots, if applicable.
- Your operating system and Python version.

### Feature Requests

If you have an idea for a new feature or improvement, feel free to start a discussion on [GitHub Discussions](https://github.com/AtahanPoyraz/Morvulus/discussions).

When suggesting a feature, consider including:

- The problem or limitation you want to address.
- Your proposed solution.
- Why this improvement would be useful.

### Security Vulnerabilities

If you discover a security vulnerability, please report it privately rather than opening a public issue. Avoid disclosing vulnerability details until they have been addressed.

## **Questions**

If you have any questions or need clarification, feel free to open a discussion, create an issue on GitHub, or reach out via email at **atahanpoyraz@gmail.com**.

Thank you for helping make Morvulus better!