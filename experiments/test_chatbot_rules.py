import pytest
from chatbot import all_answers
from difflib import SequenceMatcher
from chatbot import ask, QUESTIONS
references = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",

    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",

    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",

    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",

    "q5": "Items marked Final Sale cannot be returned."
}
labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}

def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()
    has_packaging = any(
        phrase in answer
        for phrase in ("original packaging", "original box", "in its box")
    )

    if "hammer" in question:
        return (
            ("30 days" in answer or "a month" in answer)
            and "unused" in answer
            and has_packaging 
            and "replacement" not in answer
        )

    elif "cordless drill" in question:
        return (
            ("14 days" in answer or "two weeks" in answer)
            and "unused" in answer
            and has_packaging
        )

    elif "refund" in question:
        return (
            (
                "5 to 7 business days" in answer
                or "5 and 7 working days" in answer
            )
            and (
                "original payment method" in answer
                or ("card or account" in answer and "you paid with" in answer)
            )
            and (
                "returned item" in answer
                or "once we have your return" in answer
            )
        )

    elif "saw" in question:
        return (
            (
                "free" in answer
                or "won't pay anything" in answer
                or "cover the return postage" in answer
            )
            and any(term in answer for term in ("faulty", "wrong item", "damaged"))
            and "replacement" not in answer
        )

    elif "final sale" in question:
        return (
            (
                "cannot be returned" in answer
                or "not eligible for return" in answer
            )
            and "store credit" not in answer
        )

    return False
@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)   
def test_rule_check_matches_manual_labels(item):
    
    result = rule_check(item["question"], item["answer"])
    expected = labels[item['id']]

    assert result == expected


def similarity_check(question, answer):
    question = question.lower()
    answer = answer.lower()

    if "hammer" in question:
        reference = references["q1"]

    elif "cordless drill" in question:
        reference = references["q2"]

    elif "refund" in question:
        reference = references["q3"]

    elif "saw" in question:
        reference = references["q4"]

    elif "final sale" in question:
        reference = references["q5"]

    else:
        return 0

    return SequenceMatcher(
        None,
        answer,
        reference.lower()
    ).ratio()

answers = all_answers()
threshold = 0.60
for item in answers:
    score = similarity_check(item["question"], item["answer"])
    print(item["id"], round(score, 3))


def test_similarity_outcomes():
    answers = all_answers()

    caught_bad = []
    passed_good = []
    missed_bad = []
    flagged_good = []

    for item in answers:
        score = similarity_check(
            item["question"],
            item["answer"]
        )

        passed = score >= threshold
        expected = labels[item["id"]]

        if expected is False and passed is False:
            caught_bad.append(item["id"])

        elif expected is True and passed is True:
            passed_good.append(item["id"])

        elif expected is False and passed is True:
            missed_bad.append(item["id"])

        elif expected is True and passed is False:
            flagged_good.append(item["id"])

    print("\nSIMILARITY EVALUATION")
    print("Caught bad:", len(caught_bad), caught_bad)
    print("Passed good:", len(passed_good), passed_good)
    print("Missed bad:", len(missed_bad), missed_bad)
    print("Flagged good:", len(flagged_good), flagged_good)


def test_pass_at_k():
    question = QUESTIONS[0]
    run_counts = []

    for run_number in range(1, 6):
        results = []

        for _ in range(10):
            answer = ask(question)
            results.append(rule_check(question, answer))

        passed = sum(results)
        run_counts.append(passed)

        print(f"Run {run_number}: {passed}/10 passed")

    assert all(count >= 8 for count in run_counts)

def test_rule_check_rejects_invented_replacement():
    question = "Can I return a hammer?"
    answer = (
        "You can return an unused hammer in its original packaging "
        "within 30 days for a full refund, and we'll also send you "
        "a free replacement."
    )

    assert rule_check(question, answer) is False