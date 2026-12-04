import os
from pathlib import Path

import pandas as pd
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

FEEDBACK_FILE = Path(__file__).parent / "dinecare_feedback_history.csv"


class FeedbackAnalysis(BaseModel):
    category: str = Field(
        description="Food Quality, Delivery, Reservation, Customer Service, Billing & Payment, Refund, or General Feedback"
    )
    sentiment: str = Field(description="Positive, Negative, or Neutral")
    customer_intent: str = Field(description="Customer's main intention")
    urgency_score: int = Field(ge=1, le=5, description="Urgency from 1 to 5")
    summary: str = Field(description="Short feedback summary")
    recommended_action: str = Field(description="Suggested management action")


class DineCareEngine:
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("Groq API key is missing.")

        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=api_key,
        )

        structured_llm = self.llm.with_structured_output(FeedbackAnalysis)

        classification_prompt = ChatPromptTemplate.from_messages([
            ("system", """
You are DineCare AI, a restaurant feedback analyst.

Choose one category:
Food Quality, Delivery, Reservation, Customer Service,
Billing & Payment, Refund, General Feedback.

Sentiment must be Positive, Negative, or Neutral.
Urgency score:
1 = Very Low, 2 = Low, 3 = Medium, 4 = High, 5 = Critical.

Analyze accurately. Do not invent information.
Do not approve refunds, discounts, replacements, or compensation.
"""),
            ("human", "Analyze this customer feedback:\n{customer_feedback}"),
        ])
        self.classification_chain = classification_prompt | structured_llm

        response_prompt = ChatPromptTemplate.from_messages([
            ("system", """
You are DineCare AI, a professional restaurant customer support assistant.
Write an empathetic, concise, helpful response.

Strict rules:
- Never approve refunds or replacements.
- Never promise discounts, compensation, or specific timelines.
- Never claim feedback has been forwarded or an action completed.
- Do not invent restaurant policies.
- Mention management review when appropriate.
"""),
            ("human", """
Customer Feedback:
{customer_feedback}

Feedback Analysis:
{feedback_analysis}

Restaurant Policy:
{restaurant_policy}

Recommended Action:
{recommended_action}

Priority:
{priority}

Management Review:
{management_review}

Generate the customer response.
"""),
        ])
        self.response_chain = response_prompt | self.llm | StrOutputParser()

    @staticmethod
    def assign_priority(urgency):
        if urgency >= 4:
            return "High Priority"
        if urgency == 3:
            return "Medium Priority"
        return "Low Priority"

    @staticmethod
    def check_restaurant_policy(category):
        policies = {
            "Refund": (
                "Refund requests require management review. "
                "AI cannot approve or promise refunds."
            ),
            "Billing & Payment": (
                "Duplicate payments must be verified before any refund decision."
            ),
            "Delivery": (
                "Delivery complaints must be reviewed by the delivery and restaurant teams."
            ),
            "Reservation": (
                "Reservation availability must be verified by restaurant staff."
            ),
            "Food Quality": (
                "Food quality and replacement requests require restaurant review."
            ),
        }
        return policies.get(
            category,
            "General feedback should be reviewed when necessary.",
        )

    @staticmethod
    def get_safe_action(category, feedback):
        feedback_lower = feedback.lower()

        if category == "Billing & Payment":
            return (
                "Verify payment records and investigate the billing issue. "
                "Refer refund decisions to management."
            )
        if category == "Delivery":
            if "missing" in feedback_lower:
                return (
                    "Verify the missing item against order records, investigate delivery, "
                    "and refer compensation decisions to management."
                )
            return "Investigate the delivery issue and review it with the relevant team."
        if category == "Reservation":
            return "Check reservation records and request staff review."
        if category == "Refund":
            return "Record the refund request and refer it to management for review."
        if category == "Food Quality":
            return (
                "Review the food quality complaint and refer replacement or refund "
                "requests to management."
            )
        return "Review the feedback and determine whether further action is required."

    @staticmethod
    def management_review(urgency):
        if urgency >= 4:
            return "Immediate management review recommended."
        if urgency == 3:
            return "Normal support team review recommended."
        return "Record feedback for routine monitoring."

    def process_customer_feedback(self, customer_id, feedback):
        analysis = self.classification_chain.invoke({
            "customer_feedback": feedback
        })

        priority = self.assign_priority(analysis.urgency_score)
        policy = self.check_restaurant_policy(analysis.category)
        safe_action = self.get_safe_action(analysis.category, feedback)
        review = self.management_review(analysis.urgency_score)

        analysis_text = (
            f"Category: {analysis.category}\n"
            f"Sentiment: {analysis.sentiment}\n"
            f"Intent: {analysis.customer_intent}\n"
            f"Urgency: {analysis.urgency_score}/5\n"
            f"Summary: {analysis.summary}"
        )

        response = self.response_chain.invoke({
            "customer_feedback": feedback,
            "feedback_analysis": analysis_text,
            "restaurant_policy": policy,
            "recommended_action": safe_action,
            "priority": priority,
            "management_review": review,
        })

        return {
            "customer_id": customer_id,
            "feedback": feedback,
            "category": analysis.category,
            "sentiment": analysis.sentiment,
            "customer_intent": analysis.customer_intent,
            "urgency_score": analysis.urgency_score,
            "summary": analysis.summary,
            "recommended_action": safe_action,
            "priority": priority,
            "restaurant_policy": policy,
            "management_review": review,
            "customer_response": response,
        }


def save_feedback_history(records):
    new_df = pd.DataFrame(records)

    if FEEDBACK_FILE.exists():
        old_df = pd.read_csv(FEEDBACK_FILE)
        combined_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        combined_df = new_df

    combined_df = combined_df.drop_duplicates(
        subset=["customer_id", "feedback"],
        keep="first",
    )
    combined_df.to_csv(FEEDBACK_FILE, index=False)
    return combined_df


def load_feedback_history():
    if FEEDBACK_FILE.exists():
        return pd.read_csv(FEEDBACK_FILE)
    return pd.DataFrame()
