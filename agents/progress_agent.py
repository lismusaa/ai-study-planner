from .base_agent import BaseAgent

class ProgressAgent(BaseAgent):
    def decide(self):
        weak = [s for s, score in self.state["progress"].items() if score < 60]
        return {"weak_subjects": weak}
