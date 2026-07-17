import hashlib
import json

sections = [
    {
        "id": "2.1.1.1",
        "title": "Battery Life Under Typical Use",
        "level": 4,
        "v1_text": "300 measurement cycles and battery warning below 15%",
        "v2_text": "250 measurement cycles and battery warning below 10%"
    }
]

def get_sections():
    return sections


def get_node(node_id):
    for node in sections:
        if node["id"] == node_id:
            node["content_hash"] = hashlib.sha256(
                node["v2_text"].encode()
            ).hexdigest()

            return node

    return {"error": "Node not found"}


def check_changes(node_id):
    for node in sections:
        if node["id"] == node_id:
            changed = node["v1_text"] != node["v2_text"]

            return {
                "node_id": node_id,
                "changed": changed,
                "old_value": node["v1_text"],
                "new_value": node["v2_text"]
            }

    return {"error": "Node not found"}


def check_staleness(node_id):
    for node in sections:
        if node["id"] == node_id:

            stale = node["v1_text"] != node["v2_text"]

            if stale:
                return {
                    "node_id": node_id,
                    "stale": True,
                    "reason": "Generated test cases may no longer be valid because the source document changed."
                }

            return {
                "node_id": node_id,
                "stale": False,
                "reason": "No changes detected."
            }

    return {"error": "Node not found"}


def generate_test_cases(node_id):
    test_cases = {
        "2.1.1.1": [
            {
                "test_case": "TC001",
                "steps": "Drain battery below threshold and power on device.",
                "expected_result": "Low battery warning should appear."
            },
            {
                "test_case": "TC002",
                "steps": "Perform 250 measurement cycles.",
                "expected_result": "Battery should continue operating normally."
            },
            {
                "test_case": "TC003",
                "steps": "Continue usage after threshold is crossed.",
                "expected_result": "Device should display low battery icon."
            }
        ]
    }

    return {
        "node_id": node_id,
        "generated_from_version": "v2",
        "test_cases": test_cases.get(node_id, [])
    }