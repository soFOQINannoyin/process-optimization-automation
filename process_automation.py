"""
Process Optimization & Automation System
----------------------------------------
Simulates workflow mapping, categorization, and bottleneck detection.
Represents realistic operations-style analysis for People/Business Ops.
"""

from collections import Counter

# ---- SAMPLE WORKFLOW DATA ----
requests = [
    {"id": 1, "text": "I need to reset my password", "time": 12},
    {"id": 2, "text": "Issue with course registration", "time": 45},
    {"id": 3, "text": "Requesting fee receipt", "time": 8},
    {"id": 4, "text": "Laptop access not working", "time": 30},
]


# ---- RULE-BASED CLASSIFIER (LLM-ready structure) ----
def classify_request(text: str) -> str:
    text = text.lower()

    if "password" in text or "login" in text:
        return "Account Issues"
    if "course" in text or "registration" in text:
        return "Academic Support"
    if "fee" in text or "payment" in text or "receipt" in text:
        return "Finance"
    return "General Inquiry"


# ---- APPLY CATEGORIZATION ----
for r in requests:
    r["category"] = classify_request(r["text"])


# ---- BOTTLENECK ANALYSIS ----
processing_times = [r["time"] for r in requests]
avg_time = sum(processing_times) / len(processing_times)
category_counts = Counter([r["category"] for r in requests])


def main():
    print("=== PROCESS OPTIMIZATION REPORT ===")
    print("Average Processing Time:", avg_time)
    print("Category Breakdown:", category_counts)
    print("\nDetailed Records:")
    for r in requests:
        print(r)


if __name__ == "__main__":
    main()
