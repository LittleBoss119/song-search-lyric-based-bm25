# src/search_engine.py
import pickle
from pathlib import Path
from typing import List, Dict

import numpy as np

from .config import INDEX_DIR
from .preprocessing import preprocess


class BM25SongSearch:
    def __init__(self):
        self.bm25 = None
        self.metadata = None
        self._load_index()

    def _load_index(self):
        index_path = INDEX_DIR / "bm25_index.pkl"
        meta_path = INDEX_DIR / "metadata.pkl"

        if not index_path.exists() or not meta_path.exists():
            raise FileNotFoundError("Index BM25 belum dibuat. Jalankan build_index.py dulu.")

        with open(index_path, "rb") as f:
            self.bm25 = pickle.load(f)
        with open(meta_path, "rb") as f:
            meta = pickle.load(f)
            self.metadata = meta["metadata"]

    def search(self, query: str, top_k: int = 10) -> List[Dict]:
        tokens = preprocess(query)
        if not tokens:
            return []

        scores = self.bm25.get_scores(tokens)
        indices = np.argsort(scores)[::-1][:top_k]

        results = []
        query_token_set = set(tokens)

        for rank, idx in enumerate(indices, start=1):
            doc_meta = self.metadata[idx]

            # <<< PERBAIKAN DI SINI >>>
            # Ambil lirik mentah lalu preprocess lagi
            doc_lyrics = doc_meta["raw_lyrics"]
            doc_tokens = set(preprocess(doc_lyrics))
            matched_terms = list(query_token_set & doc_tokens)
            # <<< SAMPAI SINI >>>

            results.append({
                "rank": rank,
                "score": float(scores[idx]),
                "title": doc_meta["title"],
                "artist": doc_meta["artist"],
                "lyrics": doc_meta["raw_lyrics"],
                "matched_terms": matched_terms
            })

        return results
