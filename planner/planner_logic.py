from agents.agent_manager import AgentManager

def generate_study_plan():
    state = {
        "available_hours": 5,
        "mood": "medium",
        "goals": ["Math", "Physics"],
        "progress": {"Math": 55, "Physics": 80}
    }

    manager = AgentManager()
    return manager.run(state)
