def curriculum_agent(state):
    plan = state.get("plan", "")
    persona = state.get("persona", "Intermediate")

    if persona == "Beginner":
        instruction = (
            "Create a beginner-friendly curriculum with simple explanations, "
            "slow pace, and basic examples."
        )
    elif persona == "Advanced":
        instruction = (
            "Create an advanced curriculum focusing on real-world use cases, "
            "projects, and best practices."
        )
    else:
        instruction = (
            "Create an intermediate curriculum with balanced theory and practice."
        )

    curriculum = f"""
Learner Level: {persona}

{instruction}

Learning Plan:
{plan}
"""

    return {
        **state,
        "curriculum": curriculum
    }


