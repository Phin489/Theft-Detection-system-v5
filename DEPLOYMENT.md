# Deploy The Eye to GitHub + Streamlit Community Cloud

Follow these steps to put your code on GitHub and deploy on Streamlit so it opens in the browser.

---

## Before you start: Install Git (if needed)

If you don’t have Git installed:

1. Download: **https://git-scm.com/download/win**
2. Run the installer (default options are fine).
3. Restart your terminal or PC so `git` is in your PATH.

You can then use the script **`push_to_github.bat`** (see “Option A” below) or run the commands in “Option B”.

---

## Part 1: Push code to GitHub (Phin489)

### Step 1: Create a new repository on GitHub

1. Go to **https://github.com/new**
2. Sign in as **Phin489** if needed.
3. Fill in:
   - **Repository name:** `TheEye` (or `the-eye`)
   - **Description:** Real-time theft detection with YOLOv11 and WhatsApp alerts
   - **Visibility:** Public
   - Do **not** check “Add a README” (you already have one).
4. Click **Create repository**.

### Step 2: Push your code to GitHub

**Option A – Use the script (easiest)**  
1. Double‑click **`push_to_github.bat`** in the project folder.  
2. If Git asks for login, use your GitHub username and a [Personal Access Token](https://github.com/settings/tokens) (not your password).

**Option B – Use the terminal**  
Open a terminal in your project folder:

```bash
cd "C:\Users\user 2\Desktop\THE EYE"
```

Then run these commands **one by one** (first time only):

```bash
git init
git add .
git commit -m "Phase 1: The Eye - Theft detection with YOLOv11, Streamlit, WhatsApp"
git branch -M main
git remote add origin https://github.com/Phin489/TheEye.git
git push -u origin main
```

**If your repo name is different** (e.g. `the-eye`), use:

```bash
git remote add origin https://github.com/Phin489/the-eye.git
git push -u origin main
```

### Step 4: Sign in to GitHub when asked

- If Git asks for username/password, use your **GitHub username** and a **Personal Access Token** (not your normal password).
- Create a token: GitHub → **Settings** → **Developer settings** → **Personal access tokens** → **Generate new token** → give it `repo` scope.

---

## Part 2: Deploy on Streamlit Community Cloud

### Step 1: Go to Streamlit Cloud

1. Open **https://share.streamlit.io**
2. Sign in with your **GitHub** account (Phin489).

### Step 2: Deploy the app

1. Click **“New app”**.
2. Choose:
   - **Repository:** `Phin489/TheEye` (or the name you used).
   - **Branch:** `main`.
   - **Main file path:** `Home.py`.
3. Click **“Deploy!”**.

### Step 3: Wait for build

- Streamlit will install dependencies from `requirements.txt` and `packages.txt`.
- First deploy can take a few minutes.
- When it’s done, you’ll get a link like:  
  `https://theeye-xxxxx.streamlit.app`

### Step 4: Add secrets (optional – for WhatsApp)

1. In the app page on share.streamlit.io, click **“Settings”** (⚙️) → **“Secrets”**.
2. Paste your secrets in TOML format, for example:

```toml
[twilio]
account_sid = "your_twilio_account_sid"
auth_token = "your_twilio_auth_token"
whatsapp_from = "whatsapp:+14155238886"
```

3. Save. The app will redeploy and use these for WhatsApp.

---

## Important notes for Streamlit Cloud

- **No webcam on the server:** The cloud app runs on Streamlit’s servers, so it **cannot** use your laptop’s webcam. Use the cloud app for:
  - Dashboard and settings
  - Testing with **uploaded video** (if you add that option)
  - Showing the UI to others
- **Real-time webcam/CCTV:** Run the app **locally** for that:
  ```bash
  streamlit run Home.py
  ```

---

## Quick reference

| Step | Where | Action |
|------|--------|--------|
| 1 | github.com/new | Create repo `TheEye` (Public, no README) |
| 2 | Terminal in `THE EYE` folder | `git init` → `git add .` → `git commit` → `git remote` → `git push` |
| 3 | share.streamlit.io | New app → Repo: Phin489/TheEye, File: Home.py → Deploy |
| 4 | App settings | Add Twilio secrets if you use WhatsApp |

---

## Troubleshooting

- **“Repository not found”**  
  Check repo name and that it’s under **Phin489**. Use the same URL you see on GitHub: `https://github.com/Phin489/TheEye`.

- **Push rejected (e.g. “failed to push”)**  
  - If you created the repo with a README, run:
    ```bash
    git pull origin main --rebase
    git push -u origin main
    ```
  - Or create the repo **without** README and push again.

- **Build fails on Streamlit Cloud**  
  - Check the build logs on share.streamlit.io.
  - Ensure `requirements.txt` and `packages.txt` are in the **root** of the repo (same folder as `Home.py`).

- **App runs but camera doesn’t work**  
  Expected on Streamlit Cloud. Use the app locally for webcam/CCTV.

After you push to **Phin489/TheEye** and deploy with **Home.py** on Streamlit Community Cloud, the app will open in the browser at your Streamlit Cloud URL.
