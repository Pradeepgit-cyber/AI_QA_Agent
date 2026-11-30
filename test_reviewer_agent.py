# AI QA Agent - Test Reviewer Agent

import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
from datetime import datetime


def review_test_cases(requirement, test_cases):

    # STEP 1: Validate inputs

    requirement = requirement.strip()
    test_cases = test_cases.strip()

    if not requirement:
        raise ValueError("Original requirement cannot be empty.")

    if not test_cases:
        raise ValueError("Generated test cases cannot be empty.")

    # STEP 2: Load environment variables

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    # STEP 3: Create Gemini client

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=120000)
    )

    try:

        print("\nTest Reviewer Agent initialized successfully!")

        # STEP 4: Get current system date
        # This ensures Gemini does not generate an old or incorrect date.

        current_date = datetime.now().strftime("%B %d, %Y")

        print(f"Current Report Date: {current_date}")

        # STEP 5: Create prompt

        prompt = f"""
You are an experienced Senior QA Engineer
working as a Test Reviewer Agent.

Your task is to review the generated test cases
against the original software requirement.

CURRENT DATE:
{current_date}

IMPORTANT DATE INSTRUCTION:
The QA Test Review Report must use exactly this date:

{current_date}

Do not calculate, guess, assume, or generate another date.
Do not use a date from your training data.
Do not use an example date.
Always use the date supplied above.

ORIGINAL REQUIREMENT:
{requirement}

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

Expected results must be deterministic and unambiguous.

Identify expected results containing conditional outcomes
such as "OR", "either", "may", or multiple possible outcomes.

A test case should have one clear PASS/FAIL condition.

7. Missing Scenarios:
Identify important missing test scenarios.

Only identify missing scenarios that can reasonably be
derived from the provided requirement.

If additional business information is required,
mark it as:

"Pending Product Owner Clarification"

8. Unsupported Assumptions:
Identify test cases that contain business rules
not explicitly mentioned in the requirement.

IMPORTANT:
- Do not treat assumptions as confirmed requirements.
- Do not invent missing business rules.
- Explain every identified issue.
- Suggest improvements for incorrect or incomplete test cases.
- Do not invent test case IDs.
- Do not assume system behavior that is not defined.
- Clearly distinguish requirements from assumptions.

Generate a structured QA review report in the following format:


QA TEST REVIEW REPORT

To: QA Engineering Team / Test Lead

From: Senior QA Engineer (Test Reviewer Agent)

Date: {current_date}

Subject: Software Test Case Review


1. Overall Review Summary

Provide a concise summary of the quality of the generated
test cases.


2. Requirement Coverage Analysis

Check every part of the original requirement.

Where possible, provide:

Requirement Clause
Test Case Mapping
Coverage Status
Notes


3. Duplicate & Redundant Test Cases

Identify duplicate or overlapping test cases.

For every issue provide:

Test Case IDs
Issue
Recommendation

If there are no clear duplicates, explicitly state that
no duplicate test cases were identified.


4. Missing Test Scenarios

Identify important missing scenarios.

For every scenario provide:

Scenario
Reason
Requirement Traceability
Clarification Required

Do not invent unsupported business requirements.


5. Incorrect or Unsupported Assumptions

Identify test cases containing behavior not defined
in the original requirement.

For every issue provide:

Test Case ID
Unsupported Assumption
Reason
Required Clarification

If the expected behavior cannot be determined from the
requirement, mark it as:

Pending Product Owner Clarification


6. Expected Result Review

Check whether expected results are:

- Clear
- Deterministic
- Observable
- Testable
- Suitable for PASS/FAIL evaluation

Identify expected results containing ambiguous conditions
such as:

- OR
- either
- may
- might
- multiple acceptable behaviors

For every issue provide:

Test Case ID
Current Issue
Reason
Recommendation

Do not invent the correct expected behavior if it is not
defined in the requirement.


7. Improvement Recommendations

Provide clear and actionable recommendations for improving
the test cases.

Where appropriate, prioritize recommendations as:

- Critical
- High
- Medium
- Low


8. Final Review Status

Use one of the following statuses:

APPROVED

APPROVED WITH MINOR CHANGES

NEEDS REVISION

REJECTED

Provide:

Status
Reason
Next Steps


IMPORTANT FINAL INSTRUCTION:

The date shown in the report MUST be:

{current_date}

Do not replace this date with any other date.

Use simple and professional QA terminology.
"""

        # STEP 6: Model selection

        models = [
            "gemini-3.8-flash",
            "gemini-3.6-flash"
        ]

        review_generated = False
        review_report = None

        # STEP 7: Generate QA review report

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

                        review_report = response.text.strip()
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

                            print(
                                f"Retrying after {wait_time} seconds..."
                            )

                            time.sleep(wait_time)

                        else:
                            print(f"All attempts failed for {model}.")

                    else:
                        raise

            if review_generated:
                break

        if not review_generated:
            raise RuntimeError(
                "Unable to generate QA review report."
            )

        # STEP 8: Save QA review report

        with open(
            "qa_review_report.txt",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(review_report)

        print("\nQA review report saved successfully!")
        print("File: qa_review_report.txt")
        print(f"Report Date: {current_date}")

        # STEP 9: Return review report

        return review_report

    finally:

        client.close()


# Run independently when this file is executed directly

if __name__ == "__main__":

    try:

        print("\nAI QA Agent - Test Reviewer Agent")
        print("----------------------------------")

        requirement = input(
            "\nEnter original software requirement: "
        ).strip()

        file_path = "generated_test_cases.txt"

        with open(file_path, "r", encoding="utf-8") as file:
            test_cases = file.read()

        print("\nTest cases loaded successfully!")

        result = review_test_cases(
            requirement,
            test_cases
        )

        print("\n" + "=" * 60)
        print("TEST REVIEWER AGENT - QA REVIEW REPORT")
        print("=" * 60)

        print(result)

    except Exception as e:

        print(f"\nUnexpected error: {e}")

    print("\nTest Reviewer Agent execution completed.")