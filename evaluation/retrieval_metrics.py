
def calculate_metrics(
    retrieved_sources,
    relevant_sources,
    k=3
):
    """
    Calculate retrieval metrics at document-source level.
    """

    retrieved_at_k = retrieved_sources[:k]

    relevant_set = set(relevant_sources)

    retrieved_set = set(retrieved_at_k)

    relevant_retrieved = (
        retrieved_set.intersection(relevant_set)
    )

    # Hit Rate@K
    hit_rate = (
        1.0 if len(relevant_retrieved) > 0 else 0.0
    )

    # Precision@K
    precision = (
    len(relevant_retrieved) / len(retrieved_at_k)
    if retrieved_at_k else 0.0
    )

    # Recall@K
    recall = (
        len(relevant_retrieved) / len(relevant_set)
        if relevant_set else 0.0
    )

    # Mean Reciprocal Rank (per-query reciprocal rank)
    reciprocal_rank = 0.0

    for rank, source in enumerate(
        retrieved_at_k, start=1
    ):
        if source in relevant_set:
            reciprocal_rank = 1.0 / rank
            break

    return {
        "hit_rate": hit_rate,
        "precision": precision,
        "recall": recall,
        "mrr": reciprocal_rank
    }


def calculate_average_metrics(results):

    total = len(results)

    if total == 0:
        return {}

    metric_names = [
        "hit_rate",
        "precision",
        "recall",
        "mrr"
    ]

    averages = {}

    for metric in metric_names:

        averages[metric] = (
            sum(result[metric] for result in results)
            / total
        )

    return averages
