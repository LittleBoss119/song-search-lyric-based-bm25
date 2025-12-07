# src/config.py
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Folder data mentah
DATA_DIR = BASE_DIR / "data" / "raw"

# Folder menyimpan index BM25
INDEX_DIR = BASE_DIR / "index"

# Nama kolom dalam dataset Kaggle
ARTIST_COL = "Artist"
TITLE_COL = "Title"
ALBUM_COL = "Album"
DATE_COL = "Date"
LYRIC_COL = "Lyric"
YEAR_COL = "Year"
