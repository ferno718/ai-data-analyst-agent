
from rag import retrieve_documents

TEST_CASES = [
    {
        "question": "What is supervised learning?",
        "expected_topic": "supervised learning",
        "should_retrieve": True
    },
    {
        "question": "What is RAG?",
        "expected_topic": "rag",
        "should_retrieve": True
    },
    {
        "question": "What is quantum computing?",
        "expected_topic": "quantum computing",
        "should_retrieve": False
    },
    {
        "question": "How are machine learning models evaluated?",
        "expected_topic": "evaluation",
        "should_retrieve": True
    }
]


def evaluate():

    passed = 0

    for test in TEST_CASES:

        question = test["question"]

        print("\n" + "=" * 60)
        print("QUESTION:", question)

        retrieved = retrieve_documents(question)

        found = bool(retrieved)
        expected = test["should_retrieve"]

        if found == expected:
            passed += 1
            print("RESULT: PASS")
        else:
            print("RESULT: FAIL")

        print("Expected retrieval:", expected)
        print("Actual retrieval:", found)

        for index, item in enumerate(retrieved, start=1):
            print(f"\nChunk {index}")
            print("Source:", item["source"])
            print("Page:", item["page"])
            print("Distance:", item.get("distance"))
            print("Text:", item["text"][:200])

    print("\n" + "=" * 60)
    print(f"RESULT: {passed}/{len(TEST_CASES)} tests passed")


if __name__ == "__main__":
    evaluate()