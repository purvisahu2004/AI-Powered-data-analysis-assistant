
import sys
import json
from pathlib import Path
from datetime import datetime


# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from backend.app.rag.retrieval import (
    retrieve_candidate_documents,
    collection
)

from evaluation.retrieval_benchmark import BENCHMARK


# ==========================================
# CONFIGURATION
# ==========================================

K_VALUES = [3, 10, 20]

RESULTS_DIR = (
    PROJECT_ROOT / "evaluation" / "results"
)

RESULTS_FILE = (
    RESULTS_DIR / "topk_evaluation_results.json"
)


# ==========================================
# SOURCE NORMALIZATION
# ==========================================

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
    ).name.lower()


# ==========================================
# RUN TOP-K EVALUATION
# ==========================================

def run_topk_evaluation():

    total_chunks = collection.count()

    if total_chunks == 0:
        raise ValueError("ChromaDB collection is empty.")

    print("\n========== TOP-K RETRIEVAL EVALUATION ==========")

    print("Total questions:", len(BENCHMARK))
    print("Indexed chunks:", total_chunks)
    print("K values:", K_VALUES)

    print("Evaluation is performed BEFORE reranking.")

    print("===============================================\n")

    all_results = []

    recall_results = {
        k: [] for k in K_VALUES
    }

    difficulty_results = {
        difficulty: {
            k: [] for k in K_VALUES
        }
        for difficulty in ["easy", "medium", "hard"]
    }

    for index, item in enumerate(BENCHMARK, start=1):

        question = item["question"]

        relevant_sources = {
            get_source_name({"source": source})
            for source in item["relevant_sources"]
        }

        difficulty = item["difficulty"].lower()

        print(f"\nQuestion {index}/{len(BENCHMARK)}")

        print("Difficulty:", difficulty)
        print("Question:", question)

        question_result = {
            "question": question,
            "difficulty": difficulty,
            "relevant_sources": sorted(relevant_sources),
            "results": {}
        }

        try:

            # Retrieve once with the largest candidate value.
            max_k = min(max(K_VALUES), total_chunks)

            candidates = retrieve_candidate_documents(
                question=question,
                candidate_k=max_k
            )

            # Preserve the original embedding ranking.
            ranked_sources = []

            for document in candidates:

                source = get_source_name(
                    document["metadata"]
                )

                if source not in ranked_sources:
                    ranked_sources.append(source)

            for k in K_VALUES:

                # Evaluate only the first k candidate chunks.
                candidate_chunks = candidates[:k]

                # Deduplicate source names while preserving rank.
                candidate_sources = []

                for document in candidate_chunks:

                    source = get_source_name(
                        document["metadata"]
                    )

                    if source not in candidate_sources:
                        candidate_sources.append(source)

                retrieved_relevant = (
                    set(candidate_sources) & relevant_sources
                )

                recall = (
                    len(retrieved_relevant) /
                    len(relevant_sources)
                    if relevant_sources else 0.0
                )

                hit_rate = (
                    1.0 if retrieved_relevant else 0.0
                )

                recall_results[k].append(recall)

                difficulty_results[difficulty][k].append(
                    recall
                )

                question_result["results"][f"recall_at_{k}"] = recall

                question_result["results"][f"hit_rate_at_{k}"] = hit_rate

                question_result["results"][f"sources_at_{k}"] = (
                    candidate_sources
                )

                print(
                    f"Recall@{k}: {recall:.4f}"
                )

        except Exception as error:

            print("Evaluation error:", str(error))

            question_result["error"] = str(error)

        all_results.append(question_result)

    # ======================================
    # CALCULATE AVERAGE RECALL
    # ======================================

    overall_recall = {}

    for k, values in recall_results.items():

        overall_recall[f"recall_at_{k}"] = (
            sum(values) / len(values)
            if values else 0.0
        )

    difficulty_recall = {}

    for difficulty, values_by_k in difficulty_results.items():

        difficulty_recall[difficulty] = {}

        for k, values in values_by_k.items():

            difficulty_recall[difficulty][
                f"recall_at_{k}"
            ] = (
                sum(values) / len(values)
                if values else 0.0
            )

    # ======================================
    # SAVE REPORT
    # ======================================

    report = {
        "evaluation_type": "Pre-reranking Top-K Evaluation",

        "evaluation_date": datetime.now().isoformat(),

        "total_questions": len(BENCHMARK),

        "indexed_chunks": total_chunks,

        "candidate_k_values": K_VALUES,

        "overall_recall": overall_recall,

        "difficulty_recall": difficulty_recall,

        "question_results": all_results
    }

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        RESULTS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # ======================================
    # DISPLAY FINAL RESULTS
    # ======================================

    print("\n========== FINAL TOP-K RESULTS ==========")

    for metric, value in overall_recall.items():

        print(f"{metric}: {value:.4f}")

    print("\nDifficulty-wise Recall:")

    for difficulty, metrics in difficulty_recall.items():

        print(f"\n{difficulty.upper()}")

        for metric, value in metrics.items():

            print(f"{metric}: {value:.4f}")

    print("\nReport saved to:")

    print(RESULTS_FILE)

    print("\n========================================")


if __name__ == "__main__":

    run_topk_evaluation()
