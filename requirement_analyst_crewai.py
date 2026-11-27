
# AI QA Agent - CrewAI Requirement Analyst

import os

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM


# STEP 1: Load environment variables

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")


# STEP 2: Configure Google Gemini LLM

llm = LLM(
    model="gemini/gemini-3.6-flash",
    api_key=api_key,
    temperature=0.2
)


# STEP 3: Create Requirement Analyst Agent

requirement_analyst = Agent(

    role="Senior QA Requirement Analyst",

    goal=(
        "Analyze software requirements and identify "
        "functionalities, acceptance criteria, ambiguities "
        "and missing information."
    ),

    backstory=(
        "You are an experienced Senior QA Engineer with "
        "strong expertise in manual testing, functional "
        "testing and requirement analysis. You carefully "
        "analyze requirements and never invent missing "
        "business rules."
    ),

    llm=llm,

    verbose=True,

    allow_delegation=False
)

# STEP 4: Create Requirement Analysis Task

requirement_analysis_task = Task(

    description="""
    Analyze the following software requirement:

    {requirement}

    Perform these activities:

    1. Explain the requirement in simple language.
    2. Identify main functionalities.
    3. Extract acceptance criteria.
    4. Identify missing information.
    5. Identify ambiguous statements.
    6. Generate clarification questions.

    Do not invent missing business rules.
    Separate confirmed requirements from assumptions.
    """,

    expected_output="""
    A structured QA Requirement Analysis Report containing:
    1. Simple Requirement Explanation
    2. Main Functionalities
    3. Acceptance Criteria
    4. Missing Information
    5. Ambiguities
    6. Clarification Questions
    """,

    agent=requirement_analyst
)

# STEP 5: Create Crew

requirement_analyst_crew = Crew(

    agents=[requirement_analyst],

    tasks=[requirement_analysis_task],

    verbose=True
)


# STEP 6: Execute Crew

if __name__ == "__main__":

    requirement = input(
        "\nEnter your software requirement: "
    ).strip()

    if not requirement:
        raise ValueError("Requirement cannot be empty.")

    result = requirement_analyst_crew.kickoff(
        inputs={
            "requirement": requirement
        }
    )

    print("\n========== REQUIREMENT ANALYSIS REPORT ==========\n")

    print(result)

# STEP 7: Save requirement analysis report

with open(
    "crewai_requirement_analysis.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(str(result))

print("\nRequirement analysis report saved successfully!")


# STEP 8: Display Agent information

print("\nCrewAI Requirement Analyst created successfully!")

print("Role:", requirement_analyst.role)
print("Goal:", requirement_analyst.goal)
