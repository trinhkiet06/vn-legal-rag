from pathlib import Path

import pandas as pd


def load_corpus(path: Path) -> pd.DataFrame: # type: ignore
    """Đọc corpus điều luật.
    
    Đầu ra gồm các cột: doc_id, law_id, article_id, title, text, content
      - doc_id     : đổi tên từ cột 'id'
      - law_id     : phần trước dấu '#' CUỐI CÙNG trong doc_id
      - article_id : phần sau dấu '#' cuối cùng
      - content    : title + "\\n" + text, đã .strip()
    """
    df = pd.read_parquet(path)
    df1 = df.rename(columns={'id','doc_id'}) # type: ignore  # noqa: F841
    


def load_queries(queries_path: Path, qrels_path: Path) -> pd.DataFrame:
    """Đọc câu hỏi của MỘT split (train hoặc test).

    Đầu ra gồm các cột: qid, question, relevant_ids
      - relevant_ids : list các doc_id đúng của câu hỏi đó
    Chỉ giữ những câu hỏi có trong file qrels được truyền vào.
    """
    # TODO: bạn tự viết