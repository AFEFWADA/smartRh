from data.mock_data import BUDGET_PER_PERSON, AVAILABLE_BUDGET

def check_budget(num_people):
    required_budget = num_people * BUDGET_PER_PERSON
    return required_budget, required_budget <= AVAILABLE_BUDGET
