 
import os
import streamlit as st

from crewai import Agent, Task, Crew, LLM
from tools import web_search


def create_assessment(user_data):

    # Read the Groq API key from Streamlit Secrets first.
    # If unavailable, check environment variables.
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "Groq API key is missing. "
            "Please add GROQ_API_KEY in Streamlit Cloud Secrets."
        )

    # Configure Groq model
    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.3
    )

    # Create the AI agent
    fitness_agent = Agent(
        role="Fitness and Education Progress Assistant",

        goal=(
            "Analyze educational progress and general fitness goals "
            "and provide helpful, safe, practical guidance."
        ),

        backstory=(
            "You are a supportive AI assistant specializing in "
            "general fitness habits and educational progress. "
            "You provide encouraging, evidence-informed guidance."
        ),

        tools=[web_search],
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    # Create the task
    assessment_task = Task(
        description=f"""
        Analyze the following information:

        {user_data}

        Prepare a structured report with these sections:

        1. User Information
        2. Education Progress
        3. Physical Activity Progress
        4. Achievements
        5. Areas for Improvement
        6. General Recommendations
        7. Next Steps

        Instructions:
        - Use web search when relevant.
        - Do not invent information.
        - Do not make medical diagnoses.
        - Do not make recruitment or selection eligibility decisions.
        - Do not request sensitive body measurements.
        - Provide safe, age-appropriate recommendations.
        - Use clear and simple language.
        """,

        expected_output=(
            "A clear, structured report covering education progress, "
            "general physical activity, achievements, and practical "
            "next steps."
        ),

        agent=fitness_agent
    )

    # Run the CrewAI agent
    crew = Crew(
        agents=[fitness_agent],
        tasks=[assessment_task],
        verbose=False
    )

    result = crew.kickoff()

    return str(result)
