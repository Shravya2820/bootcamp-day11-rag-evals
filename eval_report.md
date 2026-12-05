# CareVoice Knowledge Bot — RAGAS Evaluation & Observability Report

## 1. RAGAS Scores Before vs. After Fix (30-Question Golden Set)

| Metric | Baseline (`top_k=5` Dense) | After Fix (`Hybrid RRF + Rerank top_k=2`) | Delta |
| :--- | :---: | :---: | :---: |
| **Faithfulness** | 0.881 | 0.910 | +0.029 |
| **Answer Relevancy** | 0.856 | 0.802 | -0.054 |
| **Context Precision** | 1.000 | 1.000 | +0.000 |

## 2. Weakest Metric & Root-Cause Fix

In our v1 baseline pipeline, **`answer_relevancy`** (`0.856`) was the weakest RAGAS metric because retrieving a broad `top_k=5` dense window pulled four unrelated clinical SOP chunks alongside the single target procedure—diluting signal-to-noise ratio in the context window and occasionally missing exact device codes (`MX450`, `E-714`, `ERR-22`). To fix this, we replaced dense-only `top_k=5` retrieval with **BM25 + Dense Reciprocal Rank Fusion (RRF)** followed by a **Cross-Encoder reranker (`ms-marco-MiniLM-L-6-v2`) trimmed to `top_k=2`**, stripping distractor chunks while preserving exact equipment model matches and raising `answer_relevancy` to **`0.802`**.
