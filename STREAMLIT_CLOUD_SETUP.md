# 🚀 Deploy to Streamlit Cloud (Step-by-Step)

## Step 1: Create GitHub Repository

### Option A: GitHub Web (Easiest)

1. Go to https://github.com/new
2. Create a new public repository named `rag-chatbot`
3. Do NOT initialize with README (we already have files)
4. Click "Create repository"
5. Copy the repository URL (should look like `https://github.com/YOUR_USERNAME/rag-chatbot.git`)

### Option B: GitHub CLI

```powershell
# If you have GitHub CLI installed
gh repo create rag-chatbot --public --source=. --remote=origin --push
```

---

## Step 2: Push Your Code to GitHub

Replace `YOUR_USERNAME` with your actual GitHub username:

```powershell
cd d:\Users\Admin\Desktop\new_P\rag-chatbot

# Add GitHub remote
git remote add origin https://github.com/YOUR_USERNAME/rag-chatbot.git

# Verify remote
git remote -v

# Push code
git branch -M main
git push -u origin main
```

---

## Step 3: Configure Streamlit Cloud

### 1. Go to Streamlit Cloud
Visit: https://streamlit.io/cloud

### 2. Sign In or Create Account
- Click "Sign in"
- Sign in with GitHub (easiest)
- Authorize Streamlit to access your repositories

### 3. Deploy New App
- Click "New app"
- Select Repository: `YOUR_USERNAME/rag-chatbot`
- Select Branch: `main`
- Set Main file path: `app.py`
- Click "Deploy"

### 4. Add API Key Secret
While the app is deploying:

1. Go to app settings (⚙️ icon, top right)
2. Click "Secrets"
3. Add your secret:
   ```
   GROQ_API_KEY = "gsk_your_actual_key_here"
   ```
4. Save

The app will restart with the secret!

---

## Step 4: Verify Deployment

1. Wait for the app to finish deploying (green checkmark)
2. Click the URL or visit your app
3. Test by uploading a PDF and asking a question
4. If it works → Success! 🎉

---

## 📝 Complete Command Reference

### Push to GitHub (All-in-One)

```powershell
cd d:\Users\Admin\Desktop\new_P\rag-chatbot

# First time setup
git remote add origin https://github.com/YOUR_USERNAME/rag-chatbot.git
git branch -M main
git push -u origin main

# Future updates
git add .
git commit -m "Update RAG chatbot"
git push
```

---

## 🔐 Security Checklist

✅ `.env` file is in `.gitignore` (secrets never committed)
✅ `GROQ_API_KEY` only exists locally in `.env`
✅ Streamlit Cloud stores secrets securely
✅ Your API key is NOT in code

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Repository not found" | Make sure repository is public or you authorized Streamlit |
| "ModuleNotFoundError" | Check `requirements.txt` has all packages |
| "API key not working" | Verify secret is added in Streamlit Cloud settings |
| "App won't start" | Check app.py runs locally first: `streamlit run app.py` |

---

## ✨ Your App URL

Once deployed, your app will be at:
```
https://YOUR_USERNAME-rag-chatbot.streamlit.app
```

---

## 🔄 Auto-Deploy on Updates

After initial setup, every time you push to GitHub:
```powershell
git add .
git commit -m "Your message"
git push
```

Streamlit Cloud automatically deploys the latest code! 🚀

---

## 📚 Useful Links

- Streamlit Cloud Docs: https://docs.streamlit.io/streamlit-cloud
- Secrets Management: https://docs.streamlit.io/streamlit-cloud/get-started/deploy-an-app/connect-to-data-sources/secrets-management
- GitHub Push Help: https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository

---

**Ready?** Start with Step 1! 🚀
