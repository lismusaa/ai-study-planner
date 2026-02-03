from agents.time_agent import TimeAgent
from agents.mood_agent import MoodAgent
from agents.goal_agent import GoalAgent
from agents.progress_agent import ProgressAgent

class AgentManager:
    def run(self, state):
        time = TimeAgent(state).decide()
        mood = MoodAgent(state).decide()
        goal = GoalAgent(state).decide()
        progress = ProgressAgent(state).decide()

        return {
            "time": time,
            "mood": mood,
            "goals": goal,
            "progress": progress
        }
