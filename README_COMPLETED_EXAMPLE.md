# Experiment Device Manager

A Python command-line project for recording laboratory devices, their locations,
current status and pending maintenance tasks. The project is used to practise a
complete software-development workflow before its code is refactored into modules.

## Current Features

- Add a device record
- Display all device records
- Search by device ID
- Update device status
- Add and display maintenance tasks

## How to Run

1. Open the project folder in VS Code.
2. Activate the virtual environment.
3. Run:

```bash
python main.py
```

## Project Structure

```text
experiment-device-manager/
├─ main.py
├─ README.md
├─ .gitignore
└─ .venv/          # local only; not uploaded to GitHub
```

## Current Version

v0.1

## Next Step

Refactor repeated input, search and display logic into reusable functions and modules.
