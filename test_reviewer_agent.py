
# AI QA Agent - Test Reviewer Agent

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# STEP 1: Load environment variables

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: Gemini API key not found.")
    exit()


# STEP 2: Create Gemini client

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=120000)
)


# STEP 3: Display agent information

print("\nAI QA Agent - Test Reviewer Agent")
print("----------------------------------")
print("Gemini client initialized successfully!")



# STEP 4: Read generated test cases from file Our Test Reviewer Agent needs the test cases as input before it can review them.

file_path = "generated_test_cases.txt"

with open(file_path, "r", encoding="utf-8") as file:
    test_cases = file.read()

print("\nTest cases loaded successfully!")
print(f"Total characters loaded: {len(test_cases)}")



# STEP 5: Create prompt for Test Reviewer Agent

prompt = f"""
You are an experienced Senior QA Engineer
working as a Test Reviewer Agent.

Your task is to review the generated test cases
against the original software requirement.

ORIGINAL REQUIREMENT:
An e-commerce application should allow registered users
to add products to their shopping cart, update product
quantities and proceed to checkout.
Users should not be allowed to checkout if their cart is empty.

GENERATED TEST CASES:
{test_cases}

Review the test cases carefully using these criteria:

1. Requirement Coverage:
   Check whether all requirements are covered.

2. Duplicate Test Cases:
   Identify test cases that test the same functionality.

3. Positive Testing:
   Check whether valid user actions are covered.

4. Negative Testing:
   Check whether invalid user actions are covered.

5. Boundary Testing:
   Check quantity boundary scenarios.

6. Expected Results:
   Verify whether expected results are clear and testable.

7. Missing Scenarios:
   Identify important missing test scenarios.

8. Unsupported Assumptions:
   Identify test cases that contain business rules
   not explicitly mentioned in the requirement.

IMPORTANT:
- Do not treat assumptions as confirmed requirements.
- Do not invent missing business rules.
- Explain every identified issue.
- Suggest improvements for incorrect or incomplete test cases.

Generate a structured QA review report with:

1. Overall Review Summary
2. Requirement Coverage
3. Duplicate Test Cases
4. Missing Test Scenarios
5. Incorrect or Unsupported Assumptions
6. Expected Result Review
7. Improvement Recommendations
8. Final Review Status

Use simple and professional QA terminology.
"""



# STEP 6: Generate QA review report using Gemini

import time
from google.genai import errors

models = [
    "gemini-3.8-flash",
    "gemini-3.6-flash"
]

review_generated = False

try:

    print("\nGenerating QA Review Report using Gemini...")

    for model in models:

        print(f"\nTrying model: {model}")

        for attempt in range(3):

            try:

                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                if response.text and response.text.strip():

                    print("\n" + "=" * 60)
                    print("TEST REVIEWER AGENT - QA REVIEW REPORT")
                    print("=" * 60)

                    # Display QA review report
                    print(response.text)

                    # Save report into a text file
                    with open("qa_review_report.txt", "w", encoding="utf-8") as file:
                        file.write(response.text)

                    print("\nQA review report saved successfully!")
                    print("File: qa_review_report.txt")

                    review_generated = True
                    break

                else:
                    print("Gemini returned an empty response.")

            except errors.APIError as e:

                print(f"Attempt {attempt + 1} failed.")
                print(f"API Error Code: {e.code}")

                if e.code in (429, 500, 503, 504):

                    if attempt < 2:

                        wait_time = (attempt + 1) * 5

                        print(f"Retrying after {wait_time} seconds...")
                        time.sleep(wait_time)

                    else:
                        print(f"All attempts failed for {model}.")

                else:
                    raise

        if review_generated:
            break

    if not review_generated:
        print("\nUnable to generate QA review report.")
        print("Please try again later.")

except Exception as e:

    print(f"\nUnexpected error: {e}")

finally:
    client.close()
    print("\nTest Reviewer Agent execution completed.")



