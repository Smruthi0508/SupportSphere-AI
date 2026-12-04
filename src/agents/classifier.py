
from crewai import Agent
from src.llm_config import get_llm


def create_classifier_agent():
    return Agent(
        role="Customer Query Classifier",
        goal=(
            "Analyze customer messages and identify "
            "their issue category, urgency, and intent."
        ),
        backstory=(
            "You are an experienced customer support "
            "analyst who accurately classifies customer issues."
        ),
        llm=get_llm(),
        verbose=True,
        allow_delegation=False
    )
