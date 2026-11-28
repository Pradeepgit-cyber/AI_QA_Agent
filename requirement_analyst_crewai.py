# AI QA Agent - CrewAI Requirement Analyst

import os

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM


# ============================================================
# STEP 1: Load environment variables
# ============================================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key not found! "
        "Please check that GEMINI_API_KEY exists in your .env file."
    )


# ============================================================
# STEP 2: Configure Google Gemini LLM
# ============================================================

llm = LLM(
    model="gemini/gemini-3.8-flash",
    api_key=api_key,
    temperature=0.2
)


# ============================================================
# STEP 3: Create Requirement Analyst Agent
# ============================================================

requirement_analyst = Agent(

    role="Senior QA Requirement Analyst",

    goal=(
        "Analyze software requirements and identify "
        "functionalities, acceptance criteria, ambiguities "
        "and missing information."
    ),

    backstory=(
        "You are an experienced Senior QA Engineer with "
        "strong expertise in manual testing, functional testing "
        "and requirement analysis. You carefully analyze "
        "requirements and never invent missing business rules."
    ),

    llm=llm,

    verbose=True,

    allow_delegation=False
)


# ============================================================
# STEP 4: Create Requirement Analysis Task
# ============================================================

requirement_analysis_task = Task(

    description="""
Analyze the following software requirement:

{requirement}

Perform these activities:

1. Explain the requirement in simple language.
2. Identify the main functionalities.
3. Extract acceptance criteria.
4. Identify missing information.
5. Identify ambiguous statements.
6. Generate clarification questions.

Important rules:
- Do not invent missing business rules.
- Separate confirmed requirements from assumptions.
- Clearly identify anything that needs clarification.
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


# ============================================================
# STEP 5: Create Crew
# ============================================================

requirement_analyst_crew = Crew(

    agents=[requirement_analyst],

    tasks=[requirement_analysis_task],

    verbose=True
)


# ============================================================
# STEP 6: Execute Crew
# ============================================================

if __name__ == "__main__":

    print("\n==============================================")
    print("       AI QA REQUIREMENT ANALYST")
    print("==============================================")

    requirement = input(
        "\nEnter your software requirement: "
    ).strip()

    if not requirement:
        raise ValueError("Requirement cannot be empty.")

    print("\nAnalyzing requirement using CrewAI...\n")

    try:

        result = requirement_analyst_crew.kickoff(
            inputs={
                "requirement": requirement
            }
        )

        # ====================================================
        # STEP 7: Display Requirement Analysis
        # ====================================================

        print(
            "\n========== REQUIREMENT ANALYSIS REPORT ==========\n"
        )

        print(result)


        # ====================================================
        # STEP 8: Save Requirement Analysis Report
        # ====================================================

        output_file = "crewai_requirement_analysis.txt"

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(str(result))

        print(
            f"\nRequirement analysis report saved successfully "
            f"to: {output_file}"
        )


        # ====================================================
        # STEP 9: Display Agent Information
        # ====================================================

        print("\n==============================================")
        print("CrewAI Requirement Analyst executed successfully!")
        print("==============================================")

        print("\nAgent Role:")
        print(requirement_analyst.role)

        print("\nAgent Goal:")
        print(requirement_analyst.goal)


    except Exception as e:

        print("\n==============================================")
        print("ERROR: CrewAI execution failed")
        print("==============================================")

        print("\nError details:")
        print(e)

        error_text = str(e).lower()

        if (
            "503" in error_text
            or "unavailable" in error_text
            or "high demand" in error_text
        ):
            print(
                "\nThe Gemini model is temporarily unavailable "
                "or experiencing high demand."
            )

            print(
                "\nThis is normally a temporary Gemini API issue, "
                "not an error in your requirement-analysis logic."
            )

            print(
                "\nPlease wait a little and run the program again."
            )

        elif "429" in error_text:

            print(
                "\nGemini returned a rate-limit/quota error."
            )

            print(
                "Check the quota available for your Gemini API key."
            )

        elif "api key" in error_text or "authentication" in error_text:

            print(
                "\nPlease check GEMINI_API_KEY in your .env file."
            )

        else:

            print(
                "\nAn unexpected error occurred. "
                "Check the error message above."
            )