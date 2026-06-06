# IT Incident Classifier
### AI-powered incident triage and classification built with Claude

An enterprise-grade IT incident classification tool that uses Claude to 
instantly analyze incident descriptions, assign priority, recommend 
immediate actions, and route to the correct team — with optional context 
enrichment for more accurate results.

---

## What It Does

Paste or type any IT incident description and the classifier returns:

- **Category & Subcategory** — Network, Security, Hardware, Software, and more
- **Priority** — Critical / High / Medium / Low with clear guidelines
- **Assigned Team** — Correct routing based on incident type
- **Estimated Resolution Time** — Based on incident complexity
- **Immediate Actions** — Step-by-step triage checklist
- **Similar Incidents** — Related failure patterns to investigate
- **Escalation Criteria** — Exactly when to escalate to the next tier

---

## Built With

- Python 3.11
- [Anthropic Claude API](https://www.anthropic.com) (claude-haiku)
- Few-shot prompt engineering for consistent structured output
- Defensive JSON parsing for production reliability

---

## Setup & Installation

### Prerequisites
- Windows, Mac, or Linux
- Internet connection

---

### Step 1 — Install Python 3.11

Download the installer from **https://www.python.org/downloads/release/python-3119/**

Click **Windows installer (64-bit)** and run it.

> **Important**: Before clicking "Install Now", check the box that says
> **"Add python.exe to PATH"** at the bottom of the installer window.

Verify the install worked by opening PowerShell and running:
python --version
You should see `Python 3.11.x`

---

### Step 2 — Get an Anthropic API Key

1. Go to **https://console.anthropic.com** and create an account
2. Navigate to **API Keys** in the left sidebar
3. Click **"Create Key"** and give it a name (e.g. `incident-classifier`)
4. Copy the key — it starts with `sk-ant-` and you won't be able to see it again

> **Never share your API key or commit it to GitHub.**
> The Anthropic API is billed by usage — for personal learning and testing
> expect to spend less than $1-2/month.

---

### Step 3 — Clone the Repository

Open PowerShell and run:
git clone https://github.com/ImNorcal247/it-incident-classifier.git
cd it-incident-classifier

If you don't have Git installed, download it from **https://git-scm.com/downloads**

---

### Step 4 — Install Dependencies
pip install anthropic

---

### Step 5 — Set Your API Key

The classifier reads your API key from an environment variable so it
is never hardcoded in the script.

**Windows (PowerShell) — temporary (current session only):**
$env:ANTHROPIC_API_KEY="your-key-here"

**Windows — permanent (survives restarts): Run that in PowerShell, replacing your-key-here with your actual key.**
[System.Environment]::SetEnvironmentVariable("ANTHROPIC_API_KEY","your-key-here","User")
Then close and reopen PowerShell for it to take effect.

**Mac/Linux — temporary:**
export ANTHROPIC_API_KEY="your-key-here"

**Mac/Linux — permanent:**
Add this line to your `~/.bashrc` or `~/.zshrc` file:
export ANTHROPIC_API_KEY="your-key-here"

---

### Step 6 — Run the Classifier
python classifier.py

The tool will first run 4 sample incidents automatically so you can
see the output format, then drop into interactive mode where you can
describe any incident and optionally add additional context.

---

### Changing the Model

By default the classifier uses `claude-haiku-4-5-20251001` which is
fast and cost-effective. To use a more capable model, open
`classifier.py` and change line 6:

```python
model="claude-haiku-4-5-20251001",   # fast, cheap — good for testing
model="claude-sonnet-4-6",           # more capable — better reasoning
```

---

### Customizing for Your Organization

Open `classifier.py` and find the `SYSTEM_PROMPT` variable. You can
add an organizational context block to improve classification accuracy
for your environment:

```python
ORGANIZATIONAL CONTEXT:
- Casino floor systems are always Priority Critical regardless of user count
- Loyalty platform outages during peak hours require immediate VP notification  
- List your critical systems, escalation contacts, and SLA thresholds here
```

The more specific your context, the more accurate the classifications.

---

## About

Built as part of an AI Engineering learning plan. This project 
demonstrates practical application of LLM APIs, prompt engineering, 
and structured output parsing in an enterprise IT operations context.

**Author:** Nick Waller — [LinkedIn](https://linkedin.com/in/nickpwaller)
