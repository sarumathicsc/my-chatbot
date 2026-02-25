# ✦ NovaMind AI — ChatGPT-style Chatbot

A full ChatGPT-style AI chatbot powered by transformer models. Runs locally in VS Code and can be deployed online.

---

## 🚀 Quick Start (5 steps)

### Step 1 — Install Python
Download from https://python.org (check ✅ "Add to PATH" during install)

### Step 2 — Open this folder in VS Code
File → Open Folder → select the `my-chatbot` folder

### Step 3 — Open Terminal in VS Code
Press `Ctrl + `` ` (backtick) or go to View → Terminal

### Step 4 — Install dependencies
```bash
pip install -r requirements.txt
```
> ⚠️ This downloads ~2GB (PyTorch + model). Takes 5–15 min on first run.

### Step 5 — Run the app
```bash
python backend.py
```

Then open your browser and go to: **http://localhost:8000** 🎉

---

## 📁 File Structure

```
my-chatbot/
├── index.html        # 💬 Chat UI (ChatGPT-style interface)
├── backend.py        # 🤖 Python AI backend server
├── requirements.txt  # 📦 Dependencies
└── README.md         # 📖 This file
```

---

## 🔄 Switching AI Models

In the app, click the model name at the top to switch between:

| Model | Quality | RAM needed |
|-------|---------|-----------|
| DialoGPT-medium | Good | ~2GB |
| DialoGPT-large | Better | ~4GB |
| Mistral-7B | Best | ~16GB |

---

## 🌐 Deploy Online (Free)

### Option A — Hugging Face Spaces (Recommended)
1. Go to https://huggingface.co → Create account
2. New Space → SDK: **Docker** or **Gradio**
3. Upload all files
4. It builds and runs automatically!

### Option B — Render.com
1. Push code to GitHub
2. Go to https://render.com → New Web Service
3. Connect your GitHub repo
4. Start command: `python backend.py`

---

## 🛠 Troubleshooting

| Problem | Fix |
|---------|-----|
| `pip not found` | Reinstall Python, check "Add to PATH" |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| Slow first response | Model is downloading, wait 2-5 min |
| Port 8000 in use | Change port in backend.py: `port=8001` |

---

## 💡 Tips
- First launch downloads the AI model (~1-2GB). Subsequent launches are fast.
- The chat remembers context within a session. Click "New Chat" to reset.
- All conversations stay on your computer — nothing is sent to external servers.
