questions = [
    {
        "question": "Python qaysi turdagi til?",
        "options": ["Compiled", "Interpreted", "Low-level"],
        "answer": 1
    },
    {
        "question": "List belgisi?",
        "options": ["{}", "()", "[]"],
        "answer": 2
    }
]

def run_test():
    score = 0

    for q in questions:
        print(q["question"])
        for i, opt in enumerate(q["options"]):
            print(i, opt)

        user = int(input("Javob: "))
        if user == q["answer"]:
            score += 1

    percent = score / len(questions) * 100
    print("📊 Natija:", percent, "%")

run_test()
