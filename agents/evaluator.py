def evaluator_agent(state):
    llm = state["llm"]
    plan = state.get("plan", "")

    response = llm.invoke(
        f"Review and improve the following learning plan:\n{plan}"
    )

    return {
        **state,
        "plan": response.content
    }
