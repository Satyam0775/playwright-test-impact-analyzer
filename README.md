# Impact Analyzer

A Python CLI tool that analyzes git diffs in a Playwright test repository to
identify which tests are impacted (added or removed) for a given commit SHA.
This helps reviewers run only affected tests instead of the entire test suite.

---

## Problem Statement

AI agents can add, remove, or modify Playwright tests in large repositories.
To review changes efficiently, it is important to know which tests are impacted
by a given commit.

This tool takes a commit SHA from the `flash-tests` repository and reports
the impacted tests along with their file paths and type of impact.

---

## Features

- Accepts a commit SHA and local repository path
- Analyzes git diff between the commit and its parent
- Detects:
  - Added tests
  - Removed tests
- Outputs a clean, readable impact summary

---

## Requirements

- Python 3.10 or higher
- GitPython

---

## Installation

```bash
pip install -r requirements.txt

Usage
python impact_analyzer.py --commit <commit_sha> --repo <path_to_flash-tests>

Example
python impact_analyzer.py --commit 75cdcc5 --repo C:\Users\satya\Downloads\flash-tests

Sample Output
🧪 IMPACT SUMMARY
================
[ADDED] safeBash tool execution to get commit SHA (tests/tool-execution/session.spec.ts)

Supported Cases

Test additions (+ test("..."))

Test removals (- test("..."))

Limitations

Test body-only modifications are not detected

Helper-based indirect impacts are not detected in this version

These can be added as future enhancements by analyzing test bodies and helper imports.

Notes

The flash-tests repository is treated as input data and is not modified

This tool focuses on direct structural changes in Playwright test files
