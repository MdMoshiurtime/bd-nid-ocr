
# 🇧🇩 BD NID OCR — Bangla + English (CLI • API • UI)

[![CI](https://img.shields.io/badge/CI-Docker%20Build-blue)](#)
[![App](https://img.shields.io/badge/Deploy-Render.com-brightgreen)](#)
[![UI](https://img.shields.io/badge/Deploy-Hugging%20Face%20Spaces-orange)](#)

**Goal:** Extract **Bangla + English** fields from Bangladesh **National ID** (front).  
**Features:** Robust preprocessing (CLAHE, deskew, denoise, threshold) • Tesseract + EasyOCR • JSON output • Overlay image • Web API (FastAPI) • Web UI (Streamlit).

> ⚠️ **PII:** Console output redacts sensitive values by default. Use the `--no_redact` flag only in trusted environments.

![Preview](docs/preview.png)

---

## ✨ What’s inside
- `nid_ocr/` — library (preprocess, OCR, parsing, redact, overlay)
- `app/server.py` — **FastAPI** (`/docs`, `/ocr`, `/health`)
- `app/streamlit_app.py` — **Streamlit UI**
- `Dockerfile` — production container with **Tesseract** (ben+eng)
- `.github/workflows/docker-build.yml` — CI sanity build
- `render.yaml` — one‑click deploy to **Render**
- `spaces/apt.txt`, `spaces/app.py` — **Hugging Face Spaces** deploy

---

## 🚀 Use online (no VS Code)

### A) Render.com — Public API
1. Fork or upload this repo to your GitHub.
2. Render → New **Web Service** → select this repo.
3. Environment: **Docker**, Port **8000** → Create.
4. Open `https://<your-service>.onrender.com/docs` and test **POST /ocr**.

### B) Hugging Face Spaces — Public UI
1. New Space → **SDK: Streamlit** → Public → name: `bd-nid-ocr`.
2. Upload files: `requirements.txt`, `spaces/apt.txt`, `spaces/app.py`, the `nid_ocr/` folder.
3. The Space builds → open the URL and use the UI to test.

---

## 🖥️ Run locally (optional)

```bash
# API
uvicorn app.server:app --host 0.0.0.0 --port 8000
# UI
streamlit run app/streamlit_app.py
```

> Requires Python 3.11 and Tesseract with Bengali (`ben`) and English (`eng`) models.

---

## 🔒 Owner-only editing (public can’t modify)
This repo is **public** so anyone can view and your teacher can evaluate your work.  
Only **you** can edit:
1. **Settings → Collaborators:** do not add others.
2. **Settings → Branches → Add rule → `main`:**  
   - Require pull request before merging  
   - Do not allow bypassing the above  
3. Keep **Actions** enabled for CI. All edits come from **your** account.

---

## 🧪 Quick Test (regex sanity)
```bash
pytest -q
```

---

## 📂 Outputs
- `outputs/nid_ocr.json` — structured fields + confidences
- `outputs/nid_ocr_overlay.png` — visual check

---

## 📜 License
MIT
