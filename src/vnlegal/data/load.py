from pathlib import Path

import pandas as pd


def load_corpus(path: Path) -> pd.DataFrame:  # type: ignore
    """Đọc corpus điều luật.

    Đầu ra gồm các cột: doc_id, law_id, article_id, title, text, content
      - doc_id     : đổi tên từ cột 'id'
      - law_id     : phần trước dấu '#' CUỐI CÙNG trong doc_id
      - article_id : phần sau dấu '#' cuối cùng
      - content    : title + "\\n" + text, đã .strip()
    """
    df = pd.read_parquet(path)

    corpus = df.rename(columns={"id": "doc_id"})  # type: ignore

    corpus[["law_id", "article_id"]] = corpus["doc_id"].str.rsplit(
        "#", n=1, expand=True
    )

    corpus["content"] = (corpus["title"] + "\n" + corpus["text"]).str.strip()

    return corpus[["doc_id", "law_id", "article_id", "title", "text", "content"]]


def load_queries(queries_path: Path, qrels_path: Path) -> pd.DataFrame:
    """Đọc câu hỏi của MỘT split (train hoặc test).

    Đầu ra gồm các cột: qid, question, relevant_ids
      - relevant_ids : list các doc_id đúng của câu hỏi đó
    Chỉ giữ những câu hỏi có trong file qrels được truyền vào.
    """
    queries = pd.read_parquet(queries_path)
    qrels = pd.read_parquet(qrels_path)

    qrels_g = qrels.groupby("query_id")["corpus_id"].agg(list)

    qrels_train = pd.merge(qrels_g, queries, how="left", on="query_id")

    qrels_train = qrels_train.rename(
        columns={"query_id": "qid", "corpus_id": "relevant_ids"}
    )

    assert (
        qrels_train["question"].notna().all()
    ), "Có qid trong qrels nhưng thiếu nội dung câu hỏi!"

    return qrels_train[["qid", "question", "relevant_ids"]]


def load_processed_queries(path: Path) -> pd.DataFrame:
    """Đọc file câu hỏi đã xử lý (data/processed/).

    parquet trả cột relevant_ids về dạng numpy.ndarray,
    hàm này đổi lại thành list của Python.
    """

    # TODO 1: đọc file parquet
    querries = pd.read_parquet(path)
    # TODO 2: đổi mỗi ô của cột relevant_ids thành list
    querries["relevant_ids"] = querries["relevant_ids"].map(lambda x: x.tolist()) # type: ignore
    # TODO 3: trả về DataFrame
    return querries
