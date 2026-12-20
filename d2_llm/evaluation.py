
import time

from structured_output import classify_feedback


test_cases = [
    {
        "feedback": "Excellent product and excellent delivery.",
        "expected": "positive"
    },
    {
        "feedback": "Terrible product. Very disappointing.",
        "expected": "negative"
    },
    {
        "feedback": "The product was excellent but delivery was terrible.",
        "expected": "mixed"
    }
]


correct = 0
total = len(test_cases)

for index, test in enumerate(test_cases, start=1):

    print(f"\nTEST {index}")

    start_time = time.perf_counter()

    try:

        result = classify_feedback(test["feedback"])

        duration = time.perf_counter() - start_time

        actual = result["sentiment"]

        if actual == test["expected"]:
            correct += 1
            status = "PASS"
        else:
            status = "FAIL"

        print("Expected:", test["expected"])
        print("Actual:", actual)
        print("Status:", status)
        print(f"Time: {duration:.2f} seconds")

    except RuntimeError as error:

        print("ERROR:", error)

accuracy = (correct / total) * 100

print("\n========== EVALUATION SUMMARY ==========")
print(f"Correct: {correct}/{total}")
print(f"Accuracy: {accuracy:.2f}%")