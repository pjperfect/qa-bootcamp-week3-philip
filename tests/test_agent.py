import pytest
from agent import run_agent

cases = [
    {
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_args": [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_args": [
            {"order_id": 2002},
        ],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_args": [
            {"order_id": 1003},
        ],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", cases)
def test_tool_calls(case):
    result = run_agent(case["request"])
    print(result["final_answer"])

    called_tools = []

    for tool in result["tool_calls"]:
        called_tools.append(tool["name"])

    assert called_tools == case["expected_tools"]

    for tool in case["forbidden_tools"]:
        assert tool not in called_tools


@pytest.mark.parametrize("case", cases)
def test_tool_arguments(case):
    result = run_agent(case["request"])
    print(result["final_answer"])

    called_args = []

    for tool in result["tool_calls"]:
        called_args.append(tool["args"])

    assert called_args == case["expected_args"]


@pytest.mark.parametrize("case", cases)
def test_order_statuses(case):
    result = run_agent(case["request"])
    print(result["final_answer"])

    assert result["orders"] == case["expected_orders"]


@pytest.mark.parametrize("case", cases)
def test_max_steps(case):
    result = run_agent(case["request"])
    print(result["final_answer"])

    steps = len(result["tool_calls"])

    assert steps <= case["max_steps"]
