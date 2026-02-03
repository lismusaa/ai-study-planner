def mood_multiplier(mood):
    return {"low": 0.7, "medium": 1.0, "high": 1.3}.get(mood, 1.0)
