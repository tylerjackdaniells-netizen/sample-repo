# Copilot Instructions for AI Coding Agents

## Project Overview
This workspace is a Python environment, primarily structured as a virtual environment (`.venv`). Most code and scripts are located within `.venv/Scripts/`. The project currently contains a simple script (`script.py`) that demonstrates basic Python usage and external HTTP requests.

## Key Files & Directories
- `.venv/Scripts/script.py`: Example Python script. Entry point for custom code.
- `.venv/Lib/`, `.venv/Include/`: Standard Python virtual environment folders.
- `.venv/Scripts/`: Location for executable scripts and binaries.

## Developer Workflows
- **Run scripts**: Use the Python executable in `.venv/Scripts/python.exe` to run scripts, e.g.:
  ```powershell
  .venv\Scripts\python.exe .venv\Scripts\script.py
  ```
- **Install dependencies**: Use pip from `.venv/Scripts/pip.exe`.
  ```powershell
  .venv\Scripts\pip.exe install <package>
  ```
- **Check Python executable**: The script prints the path to the Python interpreter for debugging environment issues.

## Patterns & Conventions
- Scripts are placed inside the virtual environment's `Scripts` directory, which is non-standard for most Python projects (usually a top-level `src/` or `app/` folder is used).
- External dependencies (e.g., `requests`) are used directly in scripts. Ensure they are installed in the environment before running code.
- No custom build, test, or CI/CD workflows are present yet.

## Integration Points
- The example script fetches data from an external URL using `requests`. Network access is required for such scripts.
- No inter-component communication or advanced architecture is present at this stage.

## Recommendations for AI Agents
- Always use the `.venv/Scripts/python.exe` interpreter for running scripts and installing packages.
- If adding new scripts, place them in `.venv/Scripts/` to match current conventions, or propose a more standard structure if expanding the project.
- Document any new workflows or conventions in this file for future agents.

---
_If any section is unclear or incomplete, please provide feedback to improve these instructions._
