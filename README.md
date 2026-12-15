# 🌙 Amanah Invest — Shariah-Compliant Robo-Advisory Prototype

**Tagline:** *"Invest with confidence. Grow with Shariah principles."*  
**Course:** Financial Innovation and Technology (Assignment 4)

## Overview
**Amanah Invest** is a Pakistan-focused digital robo-advisory and wealth-technology prototype designed to make disciplined, diversified, and Shariah-compliant investing accessible to students, salaried professionals, families, and small business owners.

## Key Features Demonstrated in the Prototype
1. **Robo-Advisory & Portfolio Construction:** Evaluates investor persona, income stability, investment horizon, and risk tolerance to recommend a target allocation across **Shariah-screened equities, Sukuk, physical gold, and Islamic money market funds**, complete with multi-year compounding projections.
2. **Automated Shariah Screening & Dividend Purification:** Screens securities against prohibited business activities and configurable financial ratios (interest-bearing debt < 33% of market cap; non-permissible income < 5% of revenue) and calculates annual dividend purification (*Tazkiyah*) charity amounts.
3. **Platform Revenue & Unit Economics Simulator:** Models Amanah Invest's transparent fee-based revenue structure (0.75% annual AUM advisory fee + optional premium reporting) against technology, operations, and Shariah governance costs.
4. **Workflow & SECP Regulatory Alignment:** Summarizes the 7-step user journey, stakeholder roles, and compliance alignment with SECP NBFC and Shariah Governance Regulations.

## Repository Structure
- `app.py` — Main Streamlit web application.
- `requirements.txt` — Python dependencies required for Streamlit Community Cloud.
- `README.md` — Project documentation and deployment guide.

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Disclaimer
This application is an **educational prototype** built for academic coursework and does not constitute financial, investment, or Shariah advice.
