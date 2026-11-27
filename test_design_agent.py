
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types


def generate_test_cases(requirement):

    # STEP 1: Validate requirement

    requirement = requirement.strip()

    if not requirement:
        raise ValueError("Requirement cannot be empty.")

    # STEP 2: Load API key

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    # STEP 3: Create Gemini client

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=120000)
    )

    try:

        # STEP 4: Create prompt

        prompt = f"""
        You are an experienced Senior QA Engineer.

        Your task is to design detailed software test cases
        based on the following software requirement.

        SOFTWARE REQUIREMENT:
        {requirement}

        Generate comprehensive test cases covering:

        1. Positive test scenarios
        2. Negative test scenarios
        3. Boundary test scenarios
        4. Functional test scenarios
        5. Validation scenarios

        For each test case, provide:

        - Test Case ID
        - Requirement ID (use REQ-001 if no ID is provided)
        - Test Scenario
        - Preconditions
        - Test Steps
        - Test Data
        - Expected Result
        - Priority (High, Medium, Low)
        - Test Type (Positive, Negative, Boundary)

        Important instructions:

        - Generate practical and executable test cases.
        - Cover all important functionalities.
        - Include negative and boundary conditions.
        - Avoid duplicate test cases.
        - Do not invent missing business rules.
        - If information is missing, mention it as an assumption
          or clarification required.
        - Write test steps in simple, clear language.

        Present the output in a structured and readable format.
        """

        # STEP 5: Model selection

        models = [
            "gemini-3.8-flash",
            "gemini-3.6-flash"
        ]

        generated_successfully = False
        test_cases = None

        # STEP 6: Generate test cases

        print("\nGenerating test cases using Gemini...")

        for model in models:

            print(f"\nTrying model: {model}")

            for attempt in range(3):

                try:

                    response = client.models.generate_content(
                        model=model,
                        contents=prompt
                    )

                    if response.text and response.text.strip():

                        test_cases = response.text
                        generated_successfully = True
                        break

                    else:
                        print("Gemini returned an empty response.")

                except errors.APIError as e:

                    print(f"Attempt {attempt + 1} failed.")
                    print(f"API Error Code: {e.code}")
                    print(f"Error Details: {e}")

                    if e.code in (429, 500, 503, 504):

                        if attempt < 2:

                            wait_time = (attempt + 1) * 5

                            print(
                                f"Retrying after {wait_time} seconds..."
                            )

                            time.sleep(wait_time)

                        else:

                            print(
                                f"All attempts failed for {model}."
                            )

                    else:
                        raise

            if generated_successfully:
                break

        # STEP 7: Return generated test cases

        if not generated_successfully:
            raise RuntimeError("Unable to generate test cases.")

        return test_cases

    finally:

        # STEP 8: Close Gemini client

        client.close()


# Run independently when this file is executed directly

if __name__ == "__main__":

    try:

        print("\nAI QA Agent - Test Design Agent")

        requirement = input(
            "\nEnter your software requirement: "
        ).strip()

        result = generate_test_cases(requirement)

        print("\n" + "=" * 60)
        print("GENERATED TEST CASES")
        print("=" * 60)

        print(result)

    except Exception as e:

        print(f"\nUnexpected error: {e}")

    print("\nTest Design Agent execution completed.")
