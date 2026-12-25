 
import os
import streamlit as st

from crewai import Agent, Task, Crew, LLM
from tools import web_search


def create_assessment(user_data):

    # Read key from Streamlit Cloud Secrets
    api_key = None

    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = None

    # Environment variable fallback
    if not api_key:
        api_key = os.environ.get("GROQ_API_KEY")

    if not api_key or not str(api_key).strip():
        raise ValueError(
            "GROQ_API_KEY was not found. "
            "Open this app's Streamlit Settings > Secrets "
            "and save GROQ_API_KEY."
        )

    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=str(api_key).strip(),
        temperature=0.3
    )

    fitness_agent = Agent(
        role="Fitness and Education Progress Assistant",
        goal="Provide safe guidance on education progress and general fitness habits.",
        backstory=(
            "You are a supportive assistant providing "
            "age-appropriate educational and general wellness guidance."
        ),
        tools=[web_search],
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    assessment_task = Task(
        description=f"""
        Analyze this information:

        {user_data}

        Create a report containing:
        1. User Information
        2. Education Progress
        3. Physical Activity Progress
        4. Achievements
        5. Areas for Improvement
        6. General Recommendations
        7. Next Steps

        Do not invent information.
        Do not make medical diagnoses or recruitment eligibility decisions.
        Use safe, age-appropriate recommendations.
        """,
        expected_output="A clear and structured progress report.",
        agent=fitness_agent
    )

    crew = Crew(
        agents=[fitness_agent],
        tasks=[assessment_task],
        verbose=False
    )

    result = crew.kickoff()

    return str(result)
