import re

RULES = [
    {
        "name": "Credential request",
        "pattern": r"\b(password|login credentials|bank details|card number)\b",
        "weight": 30,
        "description": "The message requests sensitive account or financial information."
    },
    {
        "name": "OTP request",
        "pattern": r"\b(otp|one[- ]time password|verification code)\b",
        "weight": 35,
        "description": "The message refers to an OTP or verification code."
    },
    {
        "name": "Urgency or pressure",
        "pattern": r"\b(immediately|urgent|act now|expires today|within \d+ minutes|account blocked)\b",
        "weight": 15,
        "description": "The message uses urgency or pressure to encourage quick action."
    },
    {
        "name": "Impersonation indicator",
        "pattern": r"\b(bank support|customer care|government officer|police officer|income tax department)\b",
        "weight": 20,
        "description": "The message claims an authority or institutional identity."
    },
    {
        "name": "Payment demand",
        "pattern": r"\b(send money|pay now|processing fee|claim your prize|transfer funds)\b",
        "weight": 20,
        "description": "The message contains a payment or money-transfer demand."
    },
    {
        "name": "Suspicious link indicator",
        "pattern": r"https?://|www\.",
        "weight": 15,
        "description": "The message contains a web link that should be checked before opening."
    }
]


def analyze_message(message: str) -> dict:
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Please provide a non-empty message.")

    evidence = []
    score = 0

    for rule in RULES:
        if re.search(rule["pattern"], message, re.IGNORECASE):
            score += rule["weight"]
            evidence.append({
                "indicator": rule["name"],
                "explanation": rule["description"],
                "weight": rule["weight"]
            })

    score = min(score, 100)

    if score >= 60:
        level = "High"
        recommendation = (
            "Do not click links, share OTPs, or transfer money. "
            "Verify the sender using an independently obtained official contact."
        )
    elif score >= 30:
        level = "Medium"
        recommendation = (
            "Be cautious. Independently verify the sender and any request "
            "for personal information or payment."
        )
    else:
        level = "Low"
        recommendation = (
            "No strong indicators were detected by this baseline. "
            "This does not guarantee that the message is safe."
        )

    return {
        "risk_score": score,
        "score_type": "Heuristic indicator score (not a probability)",
        "risk_level": level,
        "evidence": evidence,
        "recommendation": recommendation,
        "disclaimer": (
            "This preliminary rule-based analysis cannot establish whether "
            "a message is genuinely fraudulent or safe."
        )
    }
