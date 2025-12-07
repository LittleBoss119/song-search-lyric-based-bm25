# src/build_index.py
import pickle
from pathlib import Path
from typing import List, Dict

import pandas as pd
from rank_bm25 import BM25Okapi

from .config import DATA_DIR, INDEX_DIR, LYRIC_COL, TITLE_COL, ARTIST_COL
from .preprocessing import preprocess


def load_all_songs() -> pd.DataFrame:
    csv_files = list(DATA_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"Tidak ada file CSV di {DATA_DIR}")

    dfs = []
    for f in csv_files:
        df = pd.read_csv(f)
        dfs.append(df)

    data = pd.concat(dfs, ignore_index=True)

    # buang baris tanpa lirik
    data = data.dropna(subset=[LYRIC_COL])

    # opsional: sampling biar ringan
    # data = data.sample(n=5000, random_state=42)

    return data


def build_bm25_index():
    INDEX_DIR.mkdir(exist_ok=True, parents=True)

    print("1) Load dataset...")
    df = load_all_songs()

    print("2) Preprocessing & tokenizing lyrics...")
    corpus_tokens: List[List[str]] = []
    metadata: List[Dict] = []

    for _, row in df.iterrows():
        lyrics = str(row[LYRIC_COL])
        tokens = preprocess(lyrics)
        if not tokens:
            continue

        corpus_tokens.append(tokens)
        metadata.append({
            "title": str(row.get(TITLE_COL, "")),
            "artist": str(row.get(ARTIST_COL, "")),
            "raw_lyrics": lyrics
        })

    print(f"Total dokumen terindeks: {len(corpus_tokens)}")

    print("3) Membangun BM25 index...")
    bm25 = BM25Okapi(corpus_tokens)

    print("4) Menyimpan index...")
    with open(INDEX_DIR / "bm25_index.pkl", "wb") as f:
        pickle.dump(bm25, f)

    with open(INDEX_DIR / "metadata.pkl", "wb") as f:
        pickle.dump({"metadata": metadata}, f)

    print("Selesai. Index disimpan di folder 'index/'.")


if __name__ == "__main__":
    build_bm25_index()
