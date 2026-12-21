
import json
from pathlib import Path
from collections import Counter


# ==========================================
# FILE CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "evaluation"
    / "results"
    / "retrieval_evaluation_results.json"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "evaluation"
    / "results"
    / "retrieval_error_analysis.json"
)


# ==========================================
# SOURCE NORMALIZATION
# ==========================================

def normalize_source(source):
    """
    Normalize source filenames for reliable comparison.
    """

    return (
        Path(str(source).replace("\\", "/"))
        .name
        .strip()
        .lower()
    )


# ==========================================
# LOAD PREVIOUS EVALUATION
# ==========================================

def load_evaluation_results():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Evaluation results not found: {INPUT_FILE}"
        )

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        report = json.load(file)

    return report


# ==========================================
# ANALYZE ONE QUESTION
# ==========================================

def analyze_question(result):

    relevant_sources = {
        normalize_source(source)
        for source in result.get("relevant_sources", [])
    }

    # All candidates returned by the retrieval pipeline.
    retrieved_chunks = result.get("retrieved_chunks", [])

    candidate_sources = {
        normalize_source(chunk["source"])
        for chunk in retrieved_chunks
        if chunk.get("source")
    }

    # Final top-three sources after reranking.
    top3_sources = {
        normalize_source(source)
        for source in result.get("retrieved_sources", [])[:3]
    }

    # Sources that were never present in the candidate set.
    retrieval_misses = (
        relevant_sources - candidate_sources
    )

    # Relevant sources that were candidates but ranked
    # outside the final top three.
    ranking_errors = (
        (relevant_sources & candidate_sources)
        - top3_sources
    )

    # Relevant sources successfully present in top three.
    correctly_retrieved = (
        relevant_sources & top3_sources
    )

    # Irrelevant sources occupying the top-three positions.
    noise_sources = (
        top3_sources - relevant_sources
    )

    # Classify the question.
    if retrieval_misses and ranking_errors:

        error_type = "mixed_errors"

    elif retrieval_misses:

        error_type = "retrieval_miss"

    elif ranking_errors:

        error_type = "ranking_error"

    else:

        error_type = "correct"

    return {
        "question": result["question"],
        "difficulty": result["difficulty"],
        "error_type": error_type,

        "relevant_sources": sorted(relevant_sources),

        "candidate_sources": sorted(candidate_sources),

        "top3_sources": sorted(top3_sources),

        "correctly_retrieved": sorted(correctly_retrieved),

        "retrieval_misses": sorted(retrieval_misses),

        "ranking_errors": sorted(ranking_errors),

        "noise_sources": sorted(noise_sources)
    }


# ==========================================
# RUN ERROR ANALYSIS
# ==========================================

def run_error_analysis():

    report = load_evaluation_results()

    question_results = report.get(
        "question_results",
        []
    )

    if not question_results:
        raise ValueError(
            "No question results found in evaluation report."
        )

    successful_results = [
        result
        for result in question_results
        if result.get("metrics") is not None
    ]

    failed_questions = (
        len(question_results) - len(successful_results)
    )

    analysis_results = []

    error_counts = Counter()

    difficulty_errors = {
        "easy": Counter(),
        "medium": Counter(),
        "hard": Counter()
    }

    total_retrieval_misses = 0
    total_ranking_errors = 0
    total_noise_sources = 0

    for result in successful_results:

        analysis = analyze_question(result)

        analysis_results.append(analysis)

        error_type = analysis["error_type"]

        error_counts[error_type] += 1

        difficulty = analysis["difficulty"].lower()

        if difficulty in difficulty_errors:
            difficulty_errors[difficulty][error_type] += 1

        total_retrieval_misses += len(
            analysis["retrieval_misses"]
        )

        total_ranking_errors += len(
            analysis["ranking_errors"]
        )

        total_noise_sources += len(
            analysis["noise_sources"]
        )

    total_questions = len(analysis_results)

    # ======================================
    # FINAL SUMMARY
    # ======================================

    summary = {
        "total_questions": total_questions,

        "failed_questions": failed_questions,

        "correct_questions": error_counts["correct"],

        "retrieval_miss_questions": error_counts["retrieval_miss"],

        "ranking_error_questions": error_counts["ranking_error"],

        "mixed_error_questions": error_counts["mixed_errors"],

        "total_missing_relevant_sources": total_retrieval_misses,

        "total_relevant_sources_ranked_outside_top3": total_ranking_errors,

        "total_noise_sources_in_top3": total_noise_sources,

        "difficulty_analysis": {
            difficulty: dict(counts)
            for difficulty, counts in difficulty_errors.items()
        }
    }

    final_report = {
        "analysis_type": "Question-Level Retrieval Error Analysis",

        "input_file": str(INPUT_FILE),

        "summary": summary,

        "question_analysis": analysis_results
    }

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            final_report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # ======================================
    # DISPLAY RESULTS
    # ======================================

    print("\n========== RETRIEVAL ERROR ANALYSIS ==========")

    print("Total evaluated questions:", total_questions)

    print("Failed questions:", failed_questions)

    print("\nQuestion classification:")

    print(
        "Correct retrieval:",
        error_counts["correct"]
    )

    print(
        "Retrieval misses:",
        error_counts["retrieval_miss"]
    )

    print(
        "Ranking errors:",
        error_counts["ranking_error"]
    )

    print(
        "Mixed errors:",
        error_counts["mixed_errors"]
    )

    print("\nSource-level error counts:")

    print(
        "Missing relevant sources:",
        total_retrieval_misses
    )

    print(
        "Relevant sources ranked outside top 3:",
        total_ranking_errors
    )

    print(
        "Noise sources in top 3:",
        total_noise_sources
    )

    print("\nDifficulty-wise analysis:")

    for difficulty, counts in difficulty_errors.items():

        print(f"\n{difficulty.upper()}")

        print("Correct:", counts["correct"])

        print("Retrieval misses:", counts["retrieval_miss"])

        print("Ranking errors:", counts["ranking_error"])

        print("Mixed errors:", counts["mixed_errors"])

    # ======================================
    # DISPLAY QUESTIONS WITH ERRORS
    # ======================================

    print("\n========== QUESTIONS NEEDING IMPROVEMENT ==========")

    for analysis in analysis_results:

        if analysis["error_type"] != "correct":

            print("\nQuestion:", analysis["question"])

            print("Difficulty:", analysis["difficulty"])

            print("Error type:", analysis["error_type"])

            print(
                "Retrieval misses:",
                analysis["retrieval_misses"]
            )

            print(
                "Ranking errors:",
                analysis["ranking_errors"]
            )

            print(
                "Noise sources:",
                analysis["noise_sources"]
            )

    print("\nAnalysis report saved to:")

    print(OUTPUT_FILE)

    print("\n===============================================")


if __name__ == "__main__":

    run_error_analysis()
