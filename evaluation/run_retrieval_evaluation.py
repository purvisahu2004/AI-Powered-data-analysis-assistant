

import sys
import json
from datetime import datetime
from pathlib import Path


# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from backend.app.rag.retrieval import (
    collection,
    retrieve_relevant_documents
)

from backend.app.rag.vector_store import (
    CHROMA_DIR,
    COLLECTION_NAME
)

from evaluation.retrieval_benchmark import BENCHMARK

from evaluation.retrieval_metrics import (
    calculate_metrics,
    calculate_average_metrics
)


# Evaluation configuration
K = 3

RESULTS_DIR = Path(__file__).resolve().parent / "results"

RESULTS_FILE = (
    RESULTS_DIR / "retrieval_evaluation_results.json"
)


def get_source_name(metadata):

    source = (
        metadata.get("source")
        or metadata.get("file_path")
        or metadata.get("filename")
    )

    if not source:
        return "unknown"

    return Path(
        str(source).replace("\\", "/")
    ).name


def run_evaluation():

    if collection.count() == 0:
        raise ValueError("ChromaDB collection is empty.")

    print("\n========== RETRIEVAL EVALUATION ==========")

    print("Total benchmark questions:", len(BENCHMARK))
    print("Total indexed chunks:", collection.count())
    print("Evaluation metric: Top", K)

    print("==========================================\n")

    all_results = []

    difficulty_results = {
        "easy": [],
        "medium": [],
        "hard": []
    }

    top_k = collection.count()

    for index, item in enumerate(BENCHMARK, start=1):

        question = item["question"]
        relevant_sources = item["relevant_sources"]
        difficulty = item["difficulty"]

        print(f"\nQuestion {index}/{len(BENCHMARK)}")
        print("Difficulty:", difficulty)
        print("Question:", question)

        try:

            retrieved_documents = retrieve_relevant_documents(
                question,
                top_k=top_k
            )

            retrieved_sources = []
            retrieved_chunks = []

            for document in retrieved_documents:

                metadata = document["metadata"]
                source = get_source_name(metadata)

                retrieved_chunks.append({
                    "source": source,
                    "distance": document["distance"],
                    "content": document["content"]
                })

                if source not in retrieved_sources:
                    retrieved_sources.append(source)

            metrics = calculate_metrics(
                retrieved_sources,
                relevant_sources,
                k=K
            )

            result = {
                "question": question,
                "difficulty": difficulty,
                "relevant_sources": relevant_sources,
                "retrieved_sources": retrieved_sources[:K],
                "metrics": metrics,
                "retrieved_chunks": retrieved_chunks,
                "error": None
            }

            difficulty_results[difficulty].append(metrics)

            print("Retrieved sources:", retrieved_sources[:K])
            print("Hit Rate:", metrics["hit_rate"])
            print("Precision:", metrics["precision"])
            print("Recall:", metrics["recall"])
            print("MRR:", metrics["mrr"])

        except Exception as error:

            print("Evaluation error:", str(error))

            result = {
                "question": question,
                "difficulty": difficulty,
                "relevant_sources": relevant_sources,
                "retrieved_sources": [],
                "metrics": None,
                "retrieved_chunks": [],
                "error": str(error)
            }

        all_results.append(result)

    successful_results = [
        result["metrics"]
        for result in all_results
        if result["metrics"] is not None
    ]

    overall_metrics = calculate_average_metrics(
        successful_results
    )

    difficulty_averages = {}

    for difficulty, results in difficulty_results.items():

        difficulty_averages[difficulty] = (
            calculate_average_metrics(results)
        )

    report = {
        "evaluation_date": datetime.now().isoformat(),
        "total_questions": len(BENCHMARK),
        "successful_questions": len(successful_results),
        "failed_questions": len(BENCHMARK) - len(successful_results),
        "indexed_chunks": collection.count(),
        "k": K,
        "overall_metrics": overall_metrics,
        "difficulty_metrics": difficulty_averages,
        "question_results": all_results
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n========== FINAL RESULTS ==========")

    print("Successful questions:", len(successful_results))

    print("Failed questions:", len(BENCHMARK) - len(successful_results))

    print("\nOverall Metrics:")

    for metric, value in overall_metrics.items():
        print(f"{metric}: {value:.4f}")

    print("\nDifficulty-wise Metrics:")

    for difficulty, metrics in difficulty_averages.items():

        print(f"\n{difficulty.upper()}")

        for metric, value in metrics.items():
            print(f"{metric}: {value:.4f}")

    print("\nReport saved to:")
    print(RESULTS_FILE)

    print("\n===================================")


if __name__ == "__main__":
    run_evaluation()
