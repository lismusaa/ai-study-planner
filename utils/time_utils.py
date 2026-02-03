def split_into_sessions(hours):
    return [{"duration": 50, "break": 10} for _ in range(hours)]
