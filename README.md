# 🍽️ DineCare AI
### Restaurant Customer Support & Feedback Intelligence System

<p align="center">

**AI-Powered Restaurant Feedback Analysis & Customer Support**

[🚀 Live Demo](https://dinecare-ai-78w4srzsqzzg9sdag4zuzv.streamlit.app/)

</p>

---

## 🌐 Live Application

**Try DineCare AI:**  
https://dinecare-ai-78w4srzsqzzg9sdag4zuzv.streamlit.app/

DineCare AI is an intelligent restaurant customer support and feedback analysis system built using LangChain and Groq. It analyzes customer feedback, identifies sentiment and complaint categories, calculates urgency scores, recommends appropriate actions, and generates empathetic customer responses.

## ✨ Key Features

- **Dashboard:** Overview of customer feedback and complaint priorities.
- **AI Feedback Classification:** Automatically identifies complaint categories using structured AI output.
- **Sentiment Analysis:** Classifies feedback as Positive, Negative, or Neutral.
- **Urgency Assessment:** Assigns an urgency score from 1 to 5.
- **Customer Intent Detection:** Identifies the customer's primary concern.
- **Smart Recommendations:** Suggests policy-aware actions for restaurant management.
- **AI Response Generation:** Creates professional and empathetic customer responses.
- **Feedback History:** Stores and displays customer feedback records using CSV.
- **Customer Search:** Search feedback records using Customer ID.
- **Analytics Dashboard:** Visualizes sentiment, complaint categories, and urgency distributions.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangChain | AI workflow and chain orchestration |
| Groq API | Large Language Model integration |
| GPT-OSS-20B | AI-powered analysis and response generation |
| Pydantic | Structured AI output validation |
| Streamlit | Interactive web application |
| Pandas | Feedback data management |
| CSV | Feedback history storage |

## 📁 Project Structure

```text
DineCare-AI/
│
├── app.py
├── dinecare_workflow.py
├── requirements.txt
├── dinecare_feedback_history.csv
├── README.md
└── .gitignore
```

## ⚙️ Installation & Local Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Directory

```bash
cd DineCare-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

Set your Groq API key as an environment variable.

**macOS / Linux:**

```bash
export GROQ_API_KEY="your_groq_api_key"
```

**Windows PowerShell:**

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## ☁️ Deployment on Streamlit Community Cloud

DineCare AI is deployed using Streamlit Community Cloud.

To deploy your own version:

1. Upload the project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Select **Create App**.
5. Choose your repository and `main` branch.
6. Set the main file path to `app.py`.
7. Click **Deploy**.

### Configure Streamlit Secrets

Open your deployed application's Settings → Secrets and add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Save the configuration and reboot the application if required.

**Security:** Never upload your actual API key to GitHub or expose it in source code.

## 📊 Feedback Analysis Workflow

1. Restaurant staff enters a Customer ID and customer feedback.
2. LangChain processes the feedback through the AI classification workflow.
3. Structured output identifies:
   - Complaint category
   - Customer sentiment
   - Customer intent
   - Urgency score
   - Feedback summary
4. The system determines complaint priority.
5. Restaurant policies are checked.
6. A recommended management action is generated.
7. An empathetic customer response is drafted.
8. The processed feedback is saved in CSV history.

## 🛡️ Responsible AI & Policy Handling

DineCare AI is designed to support restaurant staff rather than replace management decisions.

- Refunds require management review.
- Duplicate payments must be verified.
- Compensation and replacement decisions require appropriate staff review.
- The system does not independently approve refunds, discounts, or compensation.
- AI-generated recommendations should be reviewed by authorized restaurant staff.

## 💾 Data Storage

Customer feedback records are stored in `dinecare_feedback_history.csv`.

The application supports:
- Saving analyzed feedback.
- Searching records by Customer ID.
- Viewing previous customer complaints.
- Downloading feedback history as a CSV file.

**Note:** Streamlit Community Cloud's local filesystem is not guaranteed to persist across restarts or redeployments. Download feedback records regularly for backup. A persistent database or external storage service is recommended for long-term production use.

## 🎯 Project Objective

The objective of DineCare AI is to improve restaurant customer support by using Artificial Intelligence and Natural Language Processing concepts to understand customer feedback, identify urgent complaints, support management decisions, and generate professional customer responses.

## 👨‍💻 Developed With

**DineCare AI — Restaurant Customer Support & Feedback Intelligence System**

Built using Python, LangChain, Groq, and Streamlit.

---

### 🚀 Live Demo

**[Launch DineCare AI Application](https://dinecare-ai-78w4srzsqzzg9sdag4zuzv.streamlit.app/)**


