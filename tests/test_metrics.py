from vnlegal.evaluation.metrics import mrr, recall_at_k

RETRIEVED = ["D", "A", "E", "B", "C"]
RELEVANT = ["A", "C"]


def test_recall_at_k():
    """Recall@1, @3, @5 của ví dụ trên."""
    # 3 dòng assert, mỗi dòng một giá trị k
    assert recall_at_k(RETRIEVED, RELEVANT, 1) == 0.0
    assert recall_at_k(RETRIEVED, RELEVANT, 3) == 0.5
    assert recall_at_k(RETRIEVED, RELEVANT, 5) == 1.0


def test_mrr():
    """Đáp án đúng đầu tiên đứng ở vị trí 2."""
    assert mrr(RETRIEVED, RELEVANT) == 0.5


def test_khong_tim_thay():
    """Không đáp án nào nằm trong retrieved."""
    # tự tạo một list đáp án không có trong RETRIEVED
    list_no_find = ["F"]

    assert recall_at_k(RETRIEVED, list_no_find, 5) == 0.0
    assert mrr(RETRIEVED, list_no_find) == 0.0
