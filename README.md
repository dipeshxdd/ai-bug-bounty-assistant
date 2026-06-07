# 🛡️ AI Bug Bounty Assistant

An AI-powered security tool that analyzes raw HTTP requests and generates professional HackerOne-ready vulnerability reports — fully offline, no API key needed.

## Features
- 🔍 Detects IDOR, SSRF, XSS, SQLi, Auth Bypass, GraphQL issues, File Upload vulnerabilities
- 📄 Generates complete HackerOne-style reports
- 🎯 Suggests next payloads and attack vectors
- 💾 Download reports as Markdown
- 🔒 100% local — powered by Mistral via Ollama

## Tech Stack
- Python + Streamlit
- Ollama (Mistral 7B — runs locally)
- No API keys required

## Installation

### 1. Install Ollama
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull mistral
```

### 2. Clone & Setup
```bash
git clone https://github.com/dipeshxdd/ai-bug-bounty-assistant
cd ai-bug-bounty-assistant
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Run
```bash
# Terminal 1
ollama serve

# Terminal 2
streamlit run app.py
```

Open http://localhost:8501

## Usage
1. Paste a raw HTTP request from Burp Suite
2. Click **Analyze Request**
3. Get full vulnerability report + payload suggestions
4. Download as Markdown for HackerOne submission

## Disclaimer
For ethical security research and authorized bug bounty programs only.
