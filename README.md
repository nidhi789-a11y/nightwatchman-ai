# nightwatchman-ai
Autonomous overnight agent that fixes SonarQube issues with crash recovery


## Problem
SonarQube reports many code quality issues.
Fixing them manually is slow and repetitive.
This agent fixes simple issues overnight and opens a Pull Request for review.

## How It Works
- Fetch issues from SonarQube API
- Pick one simple issue at a time
- Apply a fix and save progress
- Resume from saved progress after a crash
- Open a Pull Request for review

## Tech Stack
- Python
- SonarQube API
- Git and GitHub

## Status
Work in progress. Building the SonarQube issue fetcher.