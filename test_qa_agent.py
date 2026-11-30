from pathlib import Path

from deepeval import assert_test
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, SingleTurnParams


# ============================================================
# STEP 1: Original Requirement
# ============================================================

requirement = """
An e-commerce application should allow registered users to add products
to their shopping cart, update product quantities and proceed to checkout.
Users should not be allowed to checkout if their cart is empty.
""".strip()


# ============================================================
# STEP 2: Read Generated Test Cases
# ============================================================

project_folder = Path(__file__).resolve().parent

test_cases_file = project_folder / "generated_test_cases.txt"

if not test_cases_file.exists():
    raise FileNotFoundError(
        "generated_test_cases.txt was not found. "
        "Run the QA workflow first."
    )


generated_test_cases = test_cases_file.read_text(
    encoding="utf-8"
).strip()


if not generated_test_cases:
    raise ValueError(
        "generated_test_cases.txt is empty."
    )


# ============================================================
# STEP 3: Create DeepEval Test Case
# ============================================================

test_case = LLMTestCase(
    input=requirement,
    actual_output=generated_test_cases
)


# ============================================================
# STEP 4: Create One Simple QA Evaluation Metric
# ============================================================

qa_quality_metric = GEval(

    name="QA Test Case Evaluation",

    criteria="""
Evaluate whether the generated software test cases satisfy
the original software requirement.

Evaluate the following:

1. Requirement Relevance
   The generated test cases should be relevant to the
   provided requirement.

2. Requirement Coverage
   The generated test cases should cover the important
   functionality explicitly stated in the requirement:
   - registered users can add products to the cart
   - users can update product quantities
   - users can proceed to checkout
   - checkout is prevented when the cart is empty

3. Test Case Quality
   The generated test cases should be clear, understandable,
   executable, and contain testable expected results.

Do not require functionality that is not stated in the
original requirement.
""",

    evaluation_params=[
        SingleTurnParams.INPUT,
        SingleTurnParams.ACTUAL_OUTPUT
    ],

    threshold=0.7
)


# ============================================================
# STEP 5: Run Evaluation
# ============================================================

def test_qa_agent():

    assert_test(
        test_case,
        [
            qa_quality_metric
        ]
    )