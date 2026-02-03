from .base_agent import BaseAgent

class MoodAgent(BaseAgent):
    def decide(self):
        mood = self.state["mood"]
        if mood == "low":
            return {"difficulty": "easy"}
        elif mood == "high":
            return {"difficulty": "hard"}
        return {"difficulty": "medium"}
