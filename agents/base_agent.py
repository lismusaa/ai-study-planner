class BaseAgent:
    def __init__(self, state):
        self.state = state

    def decide(self):
        raise NotImplementedError
