def calculate_savings_rate(income, expenses):
    savings = income - expenses
    rate = (savings / income) * 100
    return rate


print(calculate_savings_rate(30000, 24000))
