# DineCare AI

**Restaurant Customer Support & Feedback Intelligence System**

DineCare AI uses LangChain and Groq to analyze restaurant customer feedback, classify sentiment and complaint category, estimate urgency, recommend safe next steps, and draft an empathetic customer response.

## Features

- Dashboard with feedback totals and priority metrics
- AI feedback classification with structured output
- Sentiment, category, customer intent, urgency score (1–5)
- Policy-aware recommended actions and customer response generation
- CSV feedback history with customer ID search and download
- Analytics charts for sentiment, complaint categories, and urgency
- Management review guidance for higher-urgency complaints

## Project files

- `app.py` — Streamlit user interface
- `dinecare_workflow.py` — LangChain/Groq workflow and CSV functions
- `requirements.txt` — Python dependencies
- `dinecare_feedback_history.csv` — feedback history file

## Run locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment (recommended).
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set your Groq API key as an environment variable.

   macOS/Linux:

   ```bash
   export GROQ_API_KEY="your_groq_api_key"
   ```

   Windows PowerShell:

   ```powershell
   $env:GROQ_API_KEY="your_groq_api_key"
   ```

5. Start the application:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Upload these project files to a GitHub repository.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Select **Create app**, choose your repository and branch.
4. Set the main file path to `app.py`.
5. Deploy the app.
6. Open the deployed app's **Settings → Secrets** and add:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   ```

7. Save the secret and reboot the app if required.

**Security:** Never put your Groq API key in `app.py`, `README.md`, a CSV file, or a public GitHub repository. Use Streamlit Secrets for deployment.

## Feedback data persistence

The app reads and writes `dinecare_feedback_history.csv` in its project directory. Streamlit Community Cloud's local filesystem is not guaranteed to be permanent; files written by the running app may be lost after a restart or redeployment. Download the CSV regularly if you need a backup. For long-term shared persistence, connect a persistent database or storage service.

## Important note

DineCare AI provides recommendations and draft responses. It does not authorize refunds, compensation, discounts, or replacements. Staff/management must review such decisions.
