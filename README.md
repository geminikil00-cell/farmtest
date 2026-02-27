# Qwen Image Analyzer

A standalone web app that lets you upload an image and ask [Qwen](https://huggingface.co/Qwen) (via DigitalOcean Gradient) what is in it.

---

## Prerequisites

- Python 3.10 or newer
- A [DigitalOcean Gradient](https://www.digitalocean.com/products/gradient) model access key

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your API key

**Option A – environment variable (recommended)**

```bash
export MODEL_ACCESS_KEY=sk-do-xxxxxxxxxxxxxxxx
```

**Option B – `.env` file**

```bash
cp .env.example .env
# Open .env and replace the placeholder with your real key
```

---

## Run

```bash
python app.py
```

Then open your browser at **http://127.0.0.1:7860**.

---

## Usage

1. Click **Upload Image** and choose any photo.
2. *(Optional)* Type a question in the **Question** box, e.g. *"Are there any animals in this photo?"*  
   If you leave it blank the app asks *"What is in this image? Describe it in detail."*
3. Click **Analyze** and read Qwen's response on the right.

---

## Notes

- This app is completely separate from the existing `index` farm manager app.
- Never commit your `.env` file or hard-code the API key — it is already excluded by `.gitignore`.
