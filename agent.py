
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
            "Analyze user-provided fitness goals and "
            "educational progress and provide helpful "
            "general guidance."
        ),

        backstory=(
            "You are a supportive AI assistant specializing "
            "in general fitness habits, wellness education "
            "and academic progress."
        ),

        tools=[web_search],
        llm=llm,
        verbose=False,
        allow_delegation=False
    )

    assessment_task = Task(
        description=f"""
        Review the following user information:

        {user_data}

        Prepare a structured progress report containing:

        1. User Information Summary
        2. Education Progress
        3. Physical Activity Progress
        4. Positive Achievements
        5. Areas for Improvement
        6. General Recommendations
        7. Suggested Next Steps

        Use web search when relevant.

        Important:
        - Do not make medical diagnoses.
        - Do not determine military eligibility.
        - Do not rank people based on body measurements.
        - Do not invent missing information.
        - Clearly distinguish suggestions from verified facts.
        - Use simple and understandable language.
        """,

        expected_output=(
            "A well-organized progress report with "
            "clear headings and practical suggestions."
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
