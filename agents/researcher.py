def researcher_agent(state):
    llm = state["llm"]
    plan = state.get("plan", "")

    response = llm.invoke(
        f"Expand this learning plan with details:\n{plan}"
    )

    return {
        **state,
        "plan": response.content
    }
