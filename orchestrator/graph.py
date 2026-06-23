from langgraph.graph import StateGraph
from langchain_google_genai import ChatGoogleGenerativeAI

from agents.persona import persona_agent
from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.evaluator import evaluator_agent
from agents.curriculum import curriculum_agent
from agents.feedback import feedback_agent


def build_graph(api_key: str):
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key
    )

    graph = StateGraph(dict)

    graph.add_node("persona", persona_agent)
    graph.add_node("planner", lambda s: planner_agent({**s, "llm": llm}))
    graph.add_node("researcher", lambda s: researcher_agent({**s, "llm": llm}))
    graph.add_node("evaluator", lambda s: evaluator_agent({**s, "llm": llm}))
    graph.add_node("curriculum", curriculum_agent)
    graph.add_node("feedback", feedback_agent)

    graph.set_entry_point("persona")

    graph.add_edge("persona", "planner")
    graph.add_edge("planner", "researcher")
    graph.add_edge("researcher", "evaluator")
    graph.add_edge("evaluator", "curriculum")
    graph.add_edge("curriculum", "feedback")

    graph.set_finish_point("feedback")

    return graph.compile()
