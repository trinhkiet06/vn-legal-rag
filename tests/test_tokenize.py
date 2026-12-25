import unicodedata

from vnlegal.retrieval.tokenize_vi import tokenize


def test_gop_tu_ghep():
    """Từ ghép được gộp bằng dấu _, dấu chấm bị bỏ."""
    assert tokenize("Người lao động được nghỉ việc.") == [
        "người",
        "lao_động",
        "được",
        "nghỉ_việc",
    ]


def test_viet_thuong_va_bo_dau_cau():
    """Chữ hoa thành chữ thường, dấu phẩy và chấm than bị bỏ."""
    assert tokenize("NGƯỜI nộp thuế, phải khai thuế!") == [
        "người",
        "nộp",
        "thuế",
        "phải",
        "khai",
        "thuế",
    ]


def test_giu_so():
    """Số điều và độ tuổi không bị mất."""
    assert tokenize("Điều 35 quy định người từ đủ 18 tuổi") == [
        "điều",
        "35",
        "quy_định",
        "người",
        "từ",
        "đủ",
        "18",
        "tuổi",
    ]


def test_dau_vao_rong():
    """Chuỗi rỗng hoặc chỉ có dấu câu trả về list rỗng."""
    assert tokenize("") == []
    assert tokenize("   ") == []
    assert tokenize("... !!!") == []


def test_nfc_va_nfd():
    """Đầu vào dạng NFD vẫn cho cùng kết quả."""
    nfd = unicodedata.normalize("NFD", "Quyền của người lao động")

    assert tokenize(nfd) == ["quyền", "của", "người", "lao_động"]
