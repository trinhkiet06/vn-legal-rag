import sys
from pathlib import Path

import pandas as pd
from datasets import load_dataset

ROOT = (
    Path(__file__).resolve().parents[1]
)  # gốc repo, tính từ vị trí của chính file này (__file__)
sys.path.append(str(ROOT / "src"))

from vnlegal.data.load import load_corpus, load_queries

RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"


def download_raw():
    REPO = "another-symato/VMTEB-Zalo-legel-retrieval"

    for cfg in ["corpus", "queries", "data_ir"]:
        dd = load_dataset(REPO, cfg)
        for split, ds in dd.items():
            out = RAW / f"{cfg}_{split}.parquet"
            ds.to_parquet(out)
            print(f"{cfg:8s} | {split:5s} → {len(ds):>6} dòng → {out.name}")


def main() -> None:
    download_raw()

    OUT.mkdir(parents=True, exist_ok=True)

    # gọi load_corpus và load_queries (train, test)
    articles = load_corpus(RAW / "corpus_train.parquet")
    q_train = load_queries(RAW / "queries_train.parquet", RAW / "data_ir_train.parquet")
    q_test = load_queries(RAW / "queries_train.parquet", RAW / "data_ir_test.parquet")

    # ghi 3 bảng ra OUT bằng .to_parquet(...), index=False
    articles.to_parquet(OUT / "articles.parquet", index=False)
    q_train.to_parquet(OUT / "queries_dev.parquet", index=False)
    q_test.to_parquet(OUT / "queries_test.parquet", index=False)
    # in shape của từng bảng để kiểm tra
    print(
        f"Kiểm tra kích thước các tệp: {articles.shape} - {q_train.shape} - {q_test.shape}"
    )


if __name__ == "__main__":
    main()
