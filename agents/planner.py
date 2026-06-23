def planner_agent(state):
    llm = state["llm"]
    goal = state["goal"]

    response = llm.invoke(
        f"Create a high-level learning plan for the goal: {goal}"
    )

    return {
        **state,
        "plan": response.content
    }
