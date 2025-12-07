graph TD
    A[User Input (Lirik/Query)] --> B(Preprocessing Query);

    subgraph BM25 Pipeline
        B --> C{Tokenisasi, Stop Word Removal, Stemming};
        C --> D[Hitung IDF (Inverse Document Frequency)];
        D --> E[Hitung Skor BM25];
        E --> F[Ranking Dokumen (Lagu)];
    end

    F --> G(Top-K Result (K Lagu Teratas));

    G --> H[Output ke UI: Judul, Artis, Highlight Kata];

    style A fill:#DCE6F1,stroke:#000
    style B fill:#F2F2F2,stroke:#333
    style C fill:#F2F2F2,stroke:#333
    style D fill:#F2F2F2,stroke:#333
    style E fill:#F2F2F2,stroke:#333
    style F fill:#F2F2F2,stroke:#333
    style G fill:#DCE6F1,stroke:#000
    style H fill:#EBF1DE,stroke:#000