
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Step 1: Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise SystemExit("GEMINI_API_KEY was not found.")

# Step 2: Connect to Gemini
client = genai.Client(api_key=api_key)

try:

    # Step 3: Get requirement
    requirement = input(
        "Enter the software requirement to test: "
    ).strip()

    if not requirement:
        raise SystemExit("Requirement cannot be empty.")

    # Step 4: Create prompt
    prompt = f"""
    You are an experienced QA Engineer.

    Analyze the following software requirement
    and generate detailed test cases:

    {requirement}

    Include:
    1. Positive test cases
    2. Negative test cases
    3. Boundary test cases

    For each test case provide:
    - Test Case ID
    - Scenario
    - Preconditions
    - Test Steps
    - Test Data
    - Expected Result
    """

    # Step 5: Select Gemini models
    models = (
        "gemini-3.8-flash",
        "gemini-3.6-flash"
    )

    response = None

    # Step 6: Generate test cases
    for index, model in enumerate(models):

        try:
            print(f"\nConnecting to {model}...")

            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            print("Response received!")
            break

        except errors.APIError as exc:

            print(f"API Error: {exc.code} - {exc.message}")

            if exc.code not in (429, 500, 503, 504):
                raise

            if index == len(models) - 1:
                raise

    # Step 7: Display results
    if response is None or not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    print("\n========== GENERATED QA TEST CASES ==========\n")
    print(response.text)

except errors.APIError as exc:

    print(
        f"Gemini API request failed ({exc.code}): {exc.message}",
        file=sys.stderr
    )

except Exception as exc:

    print(f"Unexpected error: {exc}", file=sys.stderr)

finally:

    client.close()
    print("\nAI QA Agent execution completed.")
