
# AI QA Agent - Main Workflow

from requirement_analyzer import analyze_requirement
from test_design_agent import generate_test_cases
from test_reviewer_agent import review_test_cases


# STEP 1: Get software requirement

print("\n======================================")
print("       AI QA AGENT - MAIN WORKFLOW")
print("======================================")

requirement = input(
    "\nEnter your software requirement: "
).strip()

if not requirement:
    raise ValueError("Requirement cannot be empty.")


# STEP 2: Run Requirement Analysis Agent

print("\n\nSTEP 1: REQUIREMENT ANALYSIS")

analysis_result = analyze_requirement(requirement)

print("\nRequirement Analysis Completed!")
print(analysis_result)


# STEP 3: Run Test Design Agent

print("\n\nSTEP 2: TEST CASE GENERATION")

test_cases = generate_test_cases(requirement)

print("\nTest Case Generation Completed!")

# Save generated test cases

with open(
    "generated_test_cases.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(test_cases)

print("Test cases saved successfully!")


# STEP 4: Run Test Reviewer Agent

print("\n\nSTEP 3: TEST CASE REVIEW")

review_result = review_test_cases(
    requirement,
    test_cases
)

print("\nTest Review Completed!")
print(review_result)


# STEP 5: Save final outputs

with open(
    "requirement_analysis.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write(analysis_result)


print("\n======================================")
print("       AI QA WORKFLOW COMPLETED")
print("======================================")

print("\nGenerated Files:")
print("1. requirement_analysis.txt")
print("2. generated_test_cases.txt")
print("3. qa_review_report.txt")

print("\nAll agents executed successfully!")
