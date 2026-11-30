# Loan Advisor Expert System

## Overview
This project implements a rule-based **Loan Advisor Expert System** in Python. It evaluates an applicant's employment profile, income stability, credit history, existing debt obligations, and loan goals to generate structured financial recommendations.

## Knowledge Base Specifications
- **Assertions (Facts):** 300 domain assertions (`A001` through `A300`)
- **Production Rules:** 100 forward-chaining rules (`R001` through `R100`)
- **Inference Mechanism:** Forward chaining (`if_all` and `if_any` conditions deriving `then` conclusions until convergence)
- **User Interface:** Natural language keyword matcher that maps plain English user input to initial assertions

## Package Contents
- `loan_advisor.py` — Complete Python source code containing assertions, rules, natural language parser, and forward-chaining inference engine.
- `README.txt` — Quick-start and overview instructions.
- `DOCUMENTATION.txt` — Detailed technical documentation of architecture, knowledge base design, inference workflow, and sample execution.

## How to Run
1. Ensure Python 3.x is installed on your system.
2. Open a terminal or command prompt inside the project folder.
3. Execute:
   ```bash
   python loan_advisor.py
   ```
4. Enter your employment, financial, and loan details when prompted (`Your input:`), then press Enter.
