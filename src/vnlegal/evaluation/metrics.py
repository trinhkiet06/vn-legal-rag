def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    """Tỉ lệ đáp án nằm trong k kết quả đầu.

    retrieved: doc_id đã xếp hạng, tốt nhất đứng đầu.
    relevant : các doc_id đúng.
    """
    # lấy k phần tử đầu của retrieved
    top_k = retrieved[:k]
    # tìm phần chung với relevant
    found = set(top_k) & set(relevant)

    return len(found) / len(relevant)


def mrr(retrieved: list[str], relevant: list[str]) -> float:
    """Reciprocal rank của MỘT câu hỏi.

    1 / vị trí (đếm từ 1) của đáp án đúng đầu tiên, không có thì 0.0.
    """
    # duyệt retrieved kèm vị trí, đếm từ 1
    for position, doc_id in enumerate(retrieved, start=1):
        if doc_id in relevant:
            return 1 / position
    return 0
