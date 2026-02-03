from .base_agent import BaseAgent

class GoalAgent(BaseAgent):
    def decide(self):
        return {
            "priority": self.state["goals"]
        }
