# Fraud Detection System

def calculate_risk(amount, location, hour):
    risk_score = 0
    reasons = []

    # Rule 1: High amount
    if amount > 1000:
        risk_score += 2
        reasons.append("High transaction amount")

    # Rule 2: Suspicious location
    if location.lower() not in ["usa", "canada"]:
        risk_score += 2
        reasons.append("Unusual location")

    # Rule 3: Odd transaction time
    if hour < 6 or hour > 22:
        risk_score += 1
        reasons.append("Unusual transaction time")

    # Determine risk level
    if risk_score >= 4:
        level = "HIGH RISK 🚨"
    elif risk_score >= 2:
        level = "MEDIUM RISK ⚠️"
    else:
        level = "LOW RISK ✅"

    return level, reasons


# Main program
print("=== Fraud Detection System ===")

try:
    amount = float(input("Enter transaction amount: "))
    location = input("Enter transaction location: ")
    hour = int(input("Enter transaction hour (0-23): "))

    if hour < 0 or hour > 23:
        print("Invalid hour. Must be between 0 and 23.")
        exit()

except:
    print("Invalid input. Please enter correct values.")
    exit()

level, reasons = calculate_risk(amount, location, hour)

print("\nTransaction Risk Level:", level)

if reasons:
    print("Reasons:")
    for r in reasons:
        print("-", r)