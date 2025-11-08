# 4 bussiness patner investing 3 capital in bussiness ganing 10k as profit determine formula to share profit among all patnores.
# Capitals of partners
C = [5000, 3000, 1000, 1000]  # You can change values
total_profit = 10000 # Total profit to be shared

total_capital = sum(C)  # Calculate total capital invested

# Calculate profit for each partner
profits = [(c / total_capital) * total_profit for c in C]         # Calculate profit for each partner

for i, p in enumerate(profits, start=1): # Print profit for each partner
    print(f"Profit of Partner {i}: {p:.2f}")  # Display profit with 2 decimal places

 