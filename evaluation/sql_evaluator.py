
import json
from pathlib import Path
from decimal import Decimal
from datetime import date, datetime

from backend.app.rag.llm.sql_generator import generate_sql
from backend.app.sql.executor import execute_sql

from evaluation.sql_benchmark import SQL_BENCHMARK


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "evaluation" / "results"
RESULTS_FILE = RESULTS_DIR / "sql_evaluation_results.json"


def normalize_value(value):
    """Convert database values into comparable Python values."""

    if value is None:
        return None

    if isinstance(value, bool):
        return value

    if isinstance(value, (int, float, Decimal)):
        return Decimal(str(value)).normalize()

    if isinstance(value, (date, datetime)):
        return value.isoformat()

    return str(value).strip()


def normalize_results(rows):
    """
    Normalize query results so that row order and column aliases
    do not unnecessarily affect comparison.

    Column order is preserved.
    """

    normalized_rows = []

    for row in rows:
        if isinstance(row, dict):
            values = list(row.values())
        else:
            values = list(row)

        normalized_rows.append(
            tuple(normalize_value(value) for value in values)
        )

    return sorted(normalized_rows, key=repr)


def evaluate_sql():
    total_tests = len(SQL_BENCHMARK)

    generation_success = 0
    execution_success = 0
    reference_success = 0
    semantic_correct = 0

    evaluation_results = []

    print("\n========== SQL EVALUATION STARTED ==========\n")

    for test_case in SQL_BENCHMARK:

        test_id = test_case["id"]
        question = test_case["question"]
        reference_sql = test_case["reference_sql"]

        print(f"\nTest {test_id}: {question}")

        result = {
            "test_id": test_id,
            "question": question,
            "generated_sql": None,
            "generation_success": False,
            "execution_success": False,
            "reference_success": False,
            "semantic_accuracy": False,
            "error": None
        }

        try:
            # Step 1: Generate SQL using RAG + Groq
            generation_result = generate_sql(question)

            if not generation_result.get("success"):
                result["error"] = generation_result.get(
                    "error", "SQL generation failed."
                )
                evaluation_results.append(result)
                print("Generation failed.")
                continue

            generated_sql = generation_result["generated_sql"]

            result["generated_sql"] = generated_sql
            result["generation_success"] = True
            generation_success += 1

            # Step 2: Execute generated SQL
            generated_result = execute_sql(generated_sql)

            if not generated_result.get("success"):
                result["error"] = generated_result.get(
                    "error", "Generated SQL execution failed."
                )
                evaluation_results.append(result)
                print("Generated SQL execution failed.")
                continue

            result["execution_success"] = True
            execution_success += 1

            # Step 3: Execute reference SQL
            reference_result = execute_sql(reference_sql)

            if not reference_result.get("success"):
                result["error"] = (
                    "Reference SQL execution failed: "
                    + reference_result.get("error", "Unknown error")
                )
                evaluation_results.append(result)
                print("Reference SQL execution failed.")
                continue

            result["reference_success"] = True
            reference_success += 1

            # Step 4: Compare actual database results
            generated_data = normalize_results(
                generated_result["data"]
            )

            reference_data = normalize_results(
                reference_result["data"]
            )

            if generated_data == reference_data:
                result["semantic_accuracy"] = True
                semantic_correct += 1
                print("Result: CORRECT")
            else:
                print("Result: INCORRECT")

            print("Generated rows:", generated_result["row_count"])
            print("Reference rows:", reference_result["row_count"])

        except Exception as error:
            result["error"] = str(error)
            print("Evaluation error:", str(error))

        evaluation_results.append(result)

    # Step 5: Calculate evaluation metrics
    generation_rate = (
        generation_success / total_tests * 100
        if total_tests else 0
    )

    execution_rate = (
        execution_success / total_tests * 100
        if total_tests else 0
    )

    semantic_accuracy = (
        semantic_correct / reference_success * 100
        if reference_success else 0
    )

    metrics = {
        "total_tests": total_tests,
        "generation_success": generation_success,
        "execution_success": execution_success,
        "reference_success": reference_success,
        "semantic_correct": semantic_correct,
        "sql_generation_success_rate": round(generation_rate, 2),
        "sql_execution_success_rate": round(execution_rate, 2),
        "sql_semantic_accuracy": round(semantic_accuracy, 2)
    }

    # Step 6: Save results
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output = {
        "metrics": metrics,
        "test_results": evaluation_results
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, default=str)

    # Step 7: Display final report
    print("\n========== SQL EVALUATION REPORT ==========")

    for metric, value in metrics.items():
        print(f"{metric}: {value}")

    print("\nResults saved to:", RESULTS_FILE)
    print("\n========== EVALUATION COMPLETED ==========\n")


if __name__ == "__main__":
    evaluate_sql()
