import json
from datetime import datetime

FEEDBACK_FILE = "data/feedback_store.json"


def safe_load_json(path):
    try:
        with open(path, "r") as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def feedback_agent(state):
    feedback = state.get("feedback", "")
    goal = state.get("goal", "")

    if feedback:
        record = {
            "timestamp": datetime.now().isoformat(),
            "goal": goal,
            "feedback": feedback
        }

        data = safe_load_json(FEEDBACK_FILE)
        data.append(record)

        with open(FEEDBACK_FILE, "w") as f:
            json.dump(data, f, indent=2)

    # pass-through state
    return state
