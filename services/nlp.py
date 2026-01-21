def detect_intent(message):
    if "diner" in message or "karting" in message:
        return "TEAM_BUILDING"
    return "UNKNOWN"
