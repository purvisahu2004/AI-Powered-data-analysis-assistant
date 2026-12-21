
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

report_path = (
    PROJECT_ROOT
    / "evaluation"
    / "results"
    / "retrieval_baseline.json"
)

with open(report_path, "r", encoding="utf-8") as file:
    report = json.load(file)

for index, result in enumerate(
    report["question_results"], start=1
):
    metrics = result["metrics"]

    print(f"\nQuestion {index}")
    print("Difficulty:", result["difficulty"])
    print("Question:", result["question"])

    if metrics is None:
        print("ERROR:", result["error"])
        continue

    print("Relevant:", result["relevant_sources"])
    print("Retrieved:", result["retrieved_sources"])
    print(
        "Precision:", round(metrics["precision"], 3),
        "| Recall:", round(metrics["recall"], 3),
        "| MRR:", round(metrics["mrr"], 3)
    )
