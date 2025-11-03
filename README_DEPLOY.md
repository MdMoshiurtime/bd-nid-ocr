# Deploying BD NID OCR without VS Code

This pack lets you host the project publicly, while only **you** can edit it.
You will use the **GitHub web UI** + one of two hosting options:

- **Render.com (FastAPI)** — runs the `Dockerfile` backend; public API at `/docs`
- **Hugging Face Spaces (Streamlit)** — runs the web UI; public page for anyone to try

## 0) Create a public GitHub repository (web UI)

1. Go to GitHub → **New repository** → Name: `bd-nid-ocr`
2. Set **Public**
3. Do **NOT** add collaborators (only you have write access)
4. In **Settings → Branches**, add a **branch protection rule** for `main`:
   - ✓ Require a pull request before merging
   - ✓ Do not allow bypassing the above
   (This ensures no one can push directly except you.)
5. Click **Add file → Upload files** and drag‑drop the project files:
   - All folders and files from your local project (or the fullstack zip contents)
   - The contents of this deploy pack (README_DEPLOY, workflows, render.yaml, spaces/*)

> Public repos allow forking (anyone can copy), but only **you** can edit your repo.

---

## 1) Render.com (deploy the **API**)

**What you get:** Public FastAPI at `https://<your-service>.onrender.com/docs`

**Steps**
1. Create a free account at Render and **connect your GitHub**.
2. Click **New → Web Service** → Choose your `bd-nid-ocr` repo.
3. Render detects **Docker**. Accept defaults:
   - Region: your choice
   - Branch: `main`
   - Instance: free
   - Environment: Docker
4. Set **PORT** to `8000` if prompted (our container exposes 8000).
5. Click **Create Web Service** → first build will run (takes a few minutes).

**Updates:** Any time you change the GitHub repo (your account only), Render auto‑deploys.

---

## 2) Hugging Face Spaces (deploy the **Streamlit UI**)

**What you get:** Public page for the UI at `https://huggingface.co/spaces/<you>/bd-nid-ocr`

**Steps**
1. Create a HF account → **New Space** →
   - Space name: `bd-nid-ocr`
   - **Public**
   - **SDK: Streamlit**
2. In the Space, open **Files** → **Add files** → Upload:
   - `app/streamlit_app.py` as `app.py` (rename or add a small launcher)
   - `requirements.txt`
   - `spaces/apt.txt`  (so Spaces installs Tesseract and language packs)
   - Optionally the `nid_ocr` package folder.
3. If you keep the same structure as this repo, use the **launcher** `spaces/app.py` provided here.
4. The Space will build automatically. When it’s “Running”, you’re live.

**Notes**
- Spaces supports Debian `apt.txt` to install system packages (Tesseract + languages).
- First build can take a while; subsequent pushes are incremental.
- Only you can edit your Space; the public can’t change it.

---

## 3) Continuous Integration (optional)

`.github/workflows/docker-build.yml` builds the Docker image on each push to `main`. This catches problems early.

---

## Files included in this pack

- `.github/workflows/docker-build.yml` — GitHub Actions to build the Docker image
- `render.yaml` — infra description for Render (optional; Render also autodetects)
- `spaces/apt.txt` — system packages for Hugging Face Spaces
- `spaces/app.py` — tiny launcher that runs the Streamlit app from this repo
