import sys
from pathlib import Path

import pandas as pd
import src 
ROOT = Path(__file__).resolve().parents[1]  # TODO: gốc repo, tính từ vị trí của chính file này (__file__)
sys.path.append(str(ROOT / "src")) 

from vnlegal.data.load import load_corpus, load_queries

RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed" 


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # TODO 1: gọi load_corpus và load_queries (train, test)
    articles = load_corpus(RAW/'corpus_train.parquet')
    q_train = load_queries(RAW/'queries_train.parquet',RAW/'data_ir_train.parquet')
    q_test = load_queries(RAW/'queries_train.parquet',RAW/'data_ir_test.parquet')

    # TODO 2: ghi 3 bảng ra OUT bằng .to_parquet(...), index=False
    articles.to_parquet(OUT / "articles.parquet", index=False)
    q_train.to_parquet(OUT / 'queries_dev.parquet',index=False)
    q_test.to_parquet(OUT / 'queries_test.parquet',index=False)
    
    # TODO 3: in shape của từng bảng để kiểm tra
    print(f"Kiểm tra kích thước các tệp: {articles.shape} - {q_train.shape} - {q_test.shape}")
    
    dev = pd.read_parquet(OUT / "queries_dev.parquet")
    print(type(dev.loc[0, "relevant_ids"]))

 
    
if __name__ == "__main__":
    main()
