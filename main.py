
# AI QA Agent - Day 1

#print("Welcome to AI QA Agent Project")
#requirement = input("Enter your software requirement: ")
#print("\nRequirement received successfully!")
#print("Your Requirement:", requirement)

#Day 1 – Step 2: Generate QA Test Scenarios

#print("Welcome to AI QA Agent Project")
#requirement = input("Enter your software requirement: ")

#print("\nRequirement received:")
#print(requirement)

# Define test scenarios
#test_scenarios = [
#    "Verify login with valid email and password",
#    "Verify login with invalid email",
#    "Verify login with invalid password",
#    "Verify login with blank email",
 #   "Verify login with blank password"
#]

#print("\nGenerated QA Test Scenarios:")

# Display scenarios using for loop
#for index, scenario in enumerate(test_scenarios, start=1):
    #print(f"TC{index}: {scenario}")

#Day 1 – Step 3: Make our test cases more professional

print("AI QA Agent - Test Case Generator")

requirement = input("Enter requirement: ")

test_cases = [
    {
        "id": "TC01",
        "scenario": "Valid email and password",
        "expected": "Login successful"
    },
    {
        "id": "TC02",
        "scenario": "Invalid email",
        "expected": "Error message displayed"
    },
    {
        "id": "TC03",
        "scenario": "Invalid password",
        "expected": "Login rejected"
    },
    {
        "id": "TC04",
        "scenario": "Blank email",
        "expected": "Email validation message"
    },
    {
        "id": "TC05",
        "scenario": "Blank password",
        "expected": "Password validation message"
    }
]

print("\nRequirement:", requirement)
print("\nGenerated Test Cases:\n")

for test in test_cases:
    print("Test Case ID:", test["id"])
    print("Scenario:", test["scenario"])
    print("Expected Result:", test["expected"])
    print("--------------------------")


