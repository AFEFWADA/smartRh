from data.mock_data import MIN_REQUIRED

def analyze_group(group):
    available = [e for e in group if e["available"]]
    unavailable = [e for e in group if not e["available"]]
    is_valid = len(available) >= MIN_REQUIRED
    return available, unavailable, is_valid
