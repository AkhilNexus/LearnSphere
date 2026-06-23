def persona_agent(state):
    goal = state.get("goal", "").lower()

    if any(word in goal for word in ["basics", "beginner", "from scratch", "intro"]):
        persona = "Beginner"
    elif any(word in goal for word in ["interview", "advanced", "system design", "architecture"]):
        persona = "Advanced"
    else:
        persona = "Intermediate"

    return {
        **state,
        "persona": persona
    }
