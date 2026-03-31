# Fraud Detection System

## Overview
This project is a Python-based fraud detection system that evaluates transaction risk using rule-based logic.

## Features
- Detects high-risk transactions
- Evaluates amount, location, and time
- Provides risk levels (Low, Medium, High)
- Displays reasons for flagged transactions
- Includes input validation for user safety

## Technologies Used
- Python

## How It Works
The system assigns a risk score based on:
- High transaction amounts
- Suspicious locations
- Unusual transaction times

The total score determines the final risk level.

## How to Run
```bash
python main.py

## Example Output
Transaction Risk Level: HIGH RISK 🚨  
Reasons:
- High transaction amount  
- Unusual location  
- Unusual transaction time  

## Future Improvements
- Add machine learning model  
- Store transaction history  
- Build web dashboard
