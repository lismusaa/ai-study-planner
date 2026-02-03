from .base_agent import BaseAgent

class TimeAgent(BaseAgent):
    def decide(self):
        hours = self.state["available_hours"]
        return {
            "study_blocks": min(4, hours)
        }
