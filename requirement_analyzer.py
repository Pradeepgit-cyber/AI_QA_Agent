
import os
import sys
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

# Step 1: Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise SystemExit("Gemini API key not found!")

# Step 2: Create Gemini client with 120-second timeout
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=120000)
)

try:

    # Step 3: Get requirement
    requirement = input(
        "Enter your software requirement: "
    ).strip()

    if not requirement:
        raise ValueError("Requirement cannot be empty.")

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

            if exc.code not in (429, 500, 503, 504):
                raise

            if index == len(models) - 1:
                raise

            print("Trying the backup model...")
            time.sleep(2)

    # Step 7: Display analysis
    if response is None or not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    print("\n========== REQUIREMENT ANALYSIS ==========\n")
    print(response.text)

except errors.APIError as exc:

    print(
        f"\nGemini API failed ({exc.code}): {exc.message}",
        file=sys.stderr
    )

except Exception as exc:

    print(f"\nUnexpected error: {exc}", file=sys.stderr)

finally:
    client.close()
    print("\nRequirement Analysis Agent execution completed.")
