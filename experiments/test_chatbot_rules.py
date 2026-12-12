import pytest
from chatbot import all_answers, ask
from difflib import SequenceMatcher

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

references = {
    "Can I return a hammer I bought 3 weeks ago?": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "How long do I have to return a cordless drill?": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "How long will my refund take?": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "Who pays for return shipping if my saw arrived broken?": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "Can I return an item marked Final Sale?": "Items marked Final Sale cannot be returned.",
}

THRESHOLD = 0.65


def rule_check(question, answer):
    answer = answer.lower()

    if question == "Can I return a hammer I bought 3 weeks ago?":
        return (
            ("30 days" in answer or "a month" in answer)
            and "delivery" in answer
            and "unused" in answer
            and ("original packaging" in answer or "original box" in answer)
            and "full refund" in answer
        )

    elif question == "How long do I have to return a cordless drill?":
        return (
            ("14 days" in answer or "two weeks" in answer)
            and "delivery" in answer
            and "unused" in answer
            and ("original packaging" in answer or "its box" in answer)
        )

    elif question == "How long will my refund take?":
        return (
            ("5 to 7" in answer or "between 5 and 7" in answer)
            and ("business days" in answer or "working days" in answer)
            and ("after we receive" in answer or "once we have" in answer)
        )

    elif question == "Who pays for return shipping if my saw arrived broken?":
        return ("free" in answer or "we cover" in answer or "won't pay" in answer) and (
            "faulty" in answer or "damaged" in answer or "broken" in answer
        )

    elif question == "Can I return an item marked Final Sale?":
        return "final sale" in answer and (
            "cannot be returned" in answer or "not eligible for return" in answer
        )

    return False


@pytest.mark.parametrize("case", all_answers())
def test_chatbot_rules(case):
    case_id = case["id"]
    question = case["question"]
    answer = case["answer"]

    my_result = labels[case_id]
    rule_result = rule_check(question, answer)

    assert rule_result == my_result


@pytest.mark.parametrize("case", all_answers())
def test_chatbot_similarity(case):
    case_id = case["id"]
    question = case["question"]
    answer = case["answer"]

    reference = references[question]
    score = SequenceMatcher(None, answer.lower(), reference.lower()).ratio()

    print(f"{case_id}: {score:.4f} | Label: {labels[case_id]}")

    my_result = labels[case_id]
    if score >= THRESHOLD:
        similarity_result = True
    else:
        similarity_result = False

    assert similarity_result == my_result


def test_pass_at_k():
    question = "Can I return a hammer I bought 3 weeks ago?"
    passed = 0

    for i in range(10):
        answer = ask(question)

        if rule_check(question, answer):
            passed += 1

    print(f"Accepted answers: {passed}/10")

    assert passed >= 8
