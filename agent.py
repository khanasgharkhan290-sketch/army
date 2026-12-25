 
import os

from crewai import Agent, Task, Crew, LLM
from tools import web_search


def create_assessment(user_data):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0.3
    )

    fitness_agent = Agent(
        role="Fitness and Education Progress Assistant",

        goal=(
            "Analyze educational progress and general "
            "fitness goals and provide helpful guidance."
        ),

        backstory=(
            "You are a supportive AI assistant specializing "
            "in general fitness habits and educational progress."
        ),

        tools=[web_search],
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    assessment_task = Task(
        description=f"""
        Analyze the following information:

        {user_data}

        Write a structured report with:

        1. User Information
        2. Education Progress
        3. Physical Activity Progress
        4. Achievements
        5. Areas for Improvement
        6. General Recommendations
        7. Next Steps

        Use web search when relevant.

        Do not invent information.
        Do not make medical diagnoses.
        Do not make recruitment eligibility decisions.
        Use simple language.
        """,

        expected_output=(
            "A clear and structured fitness and "
            "education progress report."
        ),

        agent=fitness_agent
    )

    crew = Crew(
        agents=[fitness_agent],
        tasks=[assessment_task],
        verbose=False
    )

    result = crew.kickoff()

    return str(result)
