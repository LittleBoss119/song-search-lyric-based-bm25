# app.py
import streamlit as st
import re

from src.search_engine import BM25SongSearch

@st.cache_resource
def load_engine():
    return BM25SongSearch()

def highlight_matches(text: str, terms):
    # simple highlighter: bungkus kata yang match
    if not terms:
        return text

    escaped = [re.escape(t) for t in terms if t]
    if not escaped:
        return text

    pattern = r"\b(" + "|".join(escaped) + r")\b"
    def repl(m):
        return f"<mark>{m.group(0)}</mark>"

    return re.sub(pattern, repl, text, flags=re.IGNORECASE)


def main():
    st.title("Sistem Pencarian Lagu Berdasarkan Lirik (BM25)")
    st.caption("Dataset: Song Lyrics Dataset (Kaggle) • Model: BM25 (Probabilistic IR)")

    engine = load_engine()

    query = st.text_area(
        "Masukkan potongan lirik (bahasa Inggris):",
        placeholder="contoh: 'love you like a love song'"
    )

    top_k = st.slider("Jumlah hasil (top-k)", 5, 30, 10)

    col1, col2 = st.columns(2)
    with col1:
        st.write("Keterangan:")
        st.write("- Ranking berdasarkan skor BM25")
        st.write("- Kata yang cocok di-highlight")
    with col2:
        st.write("Model:")
        st.write("- BM25Okapi dari rank_bm25")
        st.write("- Preprocessing: lower, clean, token, stopword")

    if st.button("Cari lagu") and query.strip():
        results = engine.search(query, top_k=top_k)

        if not results:
            st.warning("Tidak ada lagu yang cocok.")
            return

        for res in results:
            with st.container(border=True):
                st.markdown(
                    f"**{res['rank']}. {res['title']}**  \n"
                    f"*Artist: {res['artist']}*  \n"
                    f"Skor BM25: `{res['score']:.4f}`  \n"
                    f"Matched terms: `{', '.join(res['matched_terms']) or '-'} `"
                )

                snippet = res["lyrics"]
                if len(snippet) > 600:
                    snippet = snippet[:600] + "..."

                highlighted = highlight_matches(snippet, res["matched_terms"])
                st.markdown(highlighted, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
