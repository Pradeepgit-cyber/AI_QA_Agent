
import os
import sys
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors


def analyze_requirement(requirement):

    # Step 1: Validate requirement
    requirement = requirement.strip()

    if not requirement:
        raise ValueError("Requirement cannot be empty.")

    # Step 2: Load API key
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise SystemExit("Gemini API key not found!")

    # Step 3: Create Gemini client
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=120000)
    )

    try:

        # Step 4: Create prompt
        prompt = f"""
        You are an experienced Senior QA Engineer.

        Analyze this software requirement:

        {requirement}

        Perform the following activities:

        1. Explain the requirement in simple language.
        2. Identify main functionalities.
        3. Extract acceptance criteria.
        4. Identify missing information.
        5. Identify ambiguous statements.
        6. Generate clarification questions.

        Do not invent missing business rules.
        Separate confirmed requirements from assumptions.

        Keep your analysis clear and concise.
        """

        # Step 5: Model selection
        models = (
            "gemini-3.8-flash",
            "gemini-3.6-flash"
        )

        response = None

        # Step 6: Try available models
        for index, model in enumerate(models):

            try:
                print(f"\nAnalyzing using {model}...")
                print("Please wait...\n")

                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                if response.text:
                    break

                print("Empty response received.")

            except errors.APIError as exc:

                print(f"Gemini API Error: {exc.code}")
                print(exc.message)

                # Handle quota or rate-limit errors
                if exc.code == 429:

                    if index == len(models) - 1:
                        raise

                    print("\nPrimary model quota/rate limit reached.")
                    print("Switching to backup model immediately...")
                    continue

                # Handle temporary server errors
                elif exc.code in (500, 503, 504):

                    if index == len(models) - 1:
                        raise

                    print("\nTemporary server issue.")
                    print("Switching to backup model...")
                    time.sleep(2)

                # Handle other errors
                else:
                    raise

        # Step 7: Validate response
        if response is None or not response.text:
            raise RuntimeError(
                "Gemini returned an empty response."
            )

        # Step 8: Return analysis
        return response.text

    finally:
        client.close()


# Run independently when this file is executed directly
if __name__ == "__main__":

    try:
        requirement = input(
            "Enter your software requirement: "
        ).strip()

        analysis = analyze_requirement(requirement)

        print("\n========== REQUIREMENT ANALYSIS ==========\n")
        print(analysis)

    except Exception as exc:
        print(f"\nError: {exc}", file=sys.stderr)

    print("\nRequirement Analysis Agent execution completed.")
