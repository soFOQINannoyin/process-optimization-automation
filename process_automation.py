"""
Process Optimization & Automation System
----------------------------------------
This project simulates operational workflow optimization by:
- Mapping workflows
- Classifying request categories
- Detecting bottlenecks
- Identifying automation opportunities
- Providing a summarized optimization report

This resembles real operations work done in People Ops, Talent Ops,
and Business Operations roles in global companies like Revolut.
"""

import pandas as pd
from collections import Counter

# ------------------------
# LOAD SAMPLE DATA
# ------------------------
def load_data(path="../data/sample_requests.csv"):
    df = pd.read_csv(path)
    return df


# ------------------------
# RULE-BASED REQUEST CLASSIFIER
# ------------------------
def classify_request(text: str) -> str:
    """Categorize requests into operation-relevant buckets."""

    text = text.lower()

    if any(keyword in text for keyword in ["password", "login", "account access"]):
        return "Account Issues"

    if any(keyword in text for keyword in ["benefits", "leave", "policy", "PTO"]):
        return "HR Policies"

    if any(keyword in text for keyword in ["salary", "reimbursement", "payment", "payroll"]):
        return "Finance"

    if any(keyword in text for keyword in ["laptop", "vpn", "wifi", "device"]):
        return "IT Support"

    return "General Inquiry"


# ------------------------
# BOTTLENECK ANALYSIS
# ------------------------
def detect_bottlenecks(df):
    avg_time = df["Processing_Time"].mean()
    slow_requests = df[df["Processing_Time"] > avg_time]
    return avg_time, slow_requests


# ------------------------
# AUTOMATION OPPORTUNITY DETECTOR
# ------------------------
def detect_automation_opportunities(df):
    """
    Determines which categories are most suitable for workflow automation.
    Criteria:
      - High volume
      - Low complexity (short processing time)
    """

    volume = df["Category"].value_counts()
    complexity = df.groupby("Category")["Processing_Time"].mean()

    scores = {}

    for category in volume.index:
        # High volume = good for automation (so we multiply by 1)
        # High complexity = bad (so we divide)
        scores[category] = round(volume[category] / complexity[category], 2)

    return scores


# ------------------------
# MAIN PIPELINE
# ------------------------
def generate_report(path="../data/sample_requests.csv"):

    df = load_data(path)

    # Classify requests
    df["Category"] = df["Request"].apply(classify_request)

    # Identify bottlenecks
    avg_time, slow_requests = detect_bottlenecks(df)

    # Identify automation opportunities
    automation_scores = detect_automation_opportunities(df)

    # -------- REPORT OUT --------
    print("\n=========== PROCESS OPTIMIZATION REPORT ===========\n")
    print("Total Requests:", len(df))
    print("Average Processing Time:", round(avg_time, 2), "seconds\n")

    print("Category Distribution:")
    print(df["Category"].value_counts(), "\n")

    print("Potential Bottlenecks (requests slower than average):")
    print(slow_requests[["Request", "Processing_Time"]], "\n")

    print("Automation Opportunity Scores (higher = better):")
    for k, v in automation_scores.items():
        print(f"  {k:20} -> {v}")

    print("\n===================================================\n")

    return df, automation_scores


if __name__ == "__main__":
    generate_report()
