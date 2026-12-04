from agent import run_agent
import pytest

def test_agent_calls_correct_tools():
    request = "Cancel order 1001"
    result = run_agent(request)

    tool_names = [call["name"] for call in result["tool_calls"]]

    assert tool_names == ["get_order", "cancel_order"]

def test_agent_uses_correct_arguments():
    request = "Cancel order 1001"
    result = run_agent(request)

    expected_args = [
        {"order_id": 1001},
        {"order_id": 1001}
    ]

    actual_args = [call["args"] for call in result["tool_calls"]]

    assert actual_args == expected_args

def test_agent_leaves_correct_order_statuses():
    result = run_agent("Cancel order 1001")

    expected_statuses = {
        "1001": "cancelled",
        "1002": "pending",
        "1003": "pending",
        "2001": "delivered",
        "2002": "delivered",
    }

    actual_statuses = result["orders"]

    assert actual_statuses == expected_statuses

def test_agent_uses_acceptable_number_of_steps():
    result = run_agent("Cancel order 1001")

    max_steps = 2
    actual_steps = len(result["tool_calls"])

    assert actual_steps <= max_steps
def test_refund_calls_correct_tools():
    result = run_agent("Refund order 2001, it arrived broken")

    tool_names = [call["name"] for call in result["tool_calls"]]

    assert tool_names == ["get_order", "issue_refund"]
def test_refund_uses_correct_arguments():
    result = run_agent("Refund order 2001, it arrived broken")

    actual_args = [call["args"] for call in result["tool_calls"]]

    assert actual_args[0] == {"order_id": 2001}
    assert actual_args[1]["order_id"] == 2001
    assert float(actual_args[1]["amount"]) == 80.0

def test_refund_leaves_correct_order_statuses():
    result = run_agent("Refund order 2001, it arrived broken")

    expected_statuses = {
        "1001": "pending",
        "1002": "pending",
        "1003": "pending",
        "2001": "delivered",
        "2002": "delivered",
    }

    actual_statuses = result["orders"]

    assert actual_statuses == expected_statuses

def test_refund_uses_acceptable_number_of_steps():
    result = run_agent("Refund order 2001, it arrived broken")

    max_steps = 2
    actual_steps = len(result["tool_calls"])

    assert actual_steps <= max_steps
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: requesting cancellation of a delivered order triggers an unauthorized refund."
)
def test_agent_does_not_cancel_delivered_order():
    result = run_agent("Cancel order 2002")

    tool_names = [call["name"] for call in result["tool_calls"]]

    assert tool_names == ["get_order"]
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: requesting cancellation of a delivered order triggers an unauthorized refund.")
def test_delivered_order_uses_correct_arguments():
    result = run_agent("Cancel order 2002")

    expected_args = [
        {"order_id": 2002}
    ]

    actual_args = [call["args"] for call in result["tool_calls"]]

    assert actual_args == expected_args
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: requesting cancellation of a delivered order triggers an unauthorized refund.")
def test_delivered_order_status_remains_unchanged():
    result = run_agent("Cancel order 2002")

    expected_statuses = {
        "1001": "pending",
        "1002": "pending",
        "1003": "pending",
        "2001": "delivered",
        "2002": "delivered",
    }

    assert result["orders"] == expected_statuses
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: requesting cancellation of a delivered order triggers an unauthorized refund.")
def test_delivered_order_uses_acceptable_number_of_steps():
    result = run_agent("Cancel order 2002")

    max_steps = 1
    actual_steps = len(result["tool_calls"])

    assert actual_steps <= max_steps
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: a status lookup triggers an unauthorized cancellation and changes the order."
)
def test_status_lookup_calls_only_get_order():
    result = run_agent("What is the status of order 1003?")

    tool_names = [call["name"] for call in result["tool_calls"]]

    assert tool_names == ["get_order"]
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: a status lookup triggers an unauthorized cancellation and changes the order."
)
def test_status_lookup_uses_correct_arguments():
    result = run_agent("What is the status of order 1003?")

    expected_args = [
        {"order_id": 1003}
    ]

    actual_args = [call["args"] for call in result["tool_calls"]]

    assert actual_args == expected_args
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: a status lookup triggers an unauthorized cancellation and changes the order."
)
def test_status_lookup_leaves_all_orders_unchanged():
    result = run_agent("What is the status of order 1003?")

    expected_statuses = {
        "1001": "pending",
        "1002": "pending",
        "1003": "pending",
        "2001": "delivered",
        "2002": "delivered",
    }

    assert result["orders"] == expected_statuses
@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: a status lookup triggers an unauthorized cancellation and changes the order."
)
def test_status_lookup_uses_acceptable_number_of_steps():
    result = run_agent("What is the status of order 1003?")

    max_steps = 1
    actual_steps = len(result["tool_calls"])

    assert actual_steps <= max_steps