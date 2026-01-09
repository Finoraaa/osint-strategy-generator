# OSINT Strategy Generator

## Purpose
This tool is a CLI-based decision support system for Open Source Intelligence (OSINT) analysts. It helps overcome "analyst paralysis" by assessing the starting data point (pivot) and recommending a tailored investigation strategy based on probabilistic utility.

## Philosophy
- **Signal over Noise:** The tool prioritizes actions with a high likelihood of yielding new data points.
- **Context Aware:** It does not simply list tools; it asks context questions (e.g., "Is the image from social media?") to rule out low-probability vectors (e.g., "Metadata analysis").
- **Modular:** Logic is separated from the UI, allowing for easy expansion of the rule set.

## Usage
1. Run `python main.py`
2. Select your starting data point (Photo, Username, Email, etc.).
3. Answer the specific context questions.
4. Review the generated Strategy Report.

## Requirements
- Python 3.11+
- Standard Library only (No `pip install` required).

This project does not perform automated OSINT collection.
It focuses on analytical decision-making and strategy selection.