"""
Open Business AI
Business Profitability Calculator v0.1
"""

def calculate_profit(revenue, expenses):
    profit = revenue - expenses
    margin = (profit / revenue * 100) if revenue else 0
    return profit, margin


def main():
    print("Open Business AI - Profit Calculator")
    print("------------------------------------")

    try:
        revenue = float(input("Enter total revenue: "))
        expenses = float(input("Enter total expenses: "))

        if revenue < 0 or expenses < 0:
            print("Please enter non-negative values.")
            return

        profit, margin = calculate_profit(revenue, expenses)

        print("\nBusiness Performance Report")
        print(f"Total Revenue: {revenue:,.2f}")
        print(f"Total Expenses: {expenses:,.2f}")
        print(f"Net Profit: {profit:,.2f}")
        print(f"Profit Margin: {margin:.2f}%")

        if profit > 0:
            print("Status: Profitable")
        elif profit < 0:
            print("Status: Loss-making")
        else:
            print("Status: Break-even")

    except ValueError:
        print("Please enter valid numerical values.")


if __name__ == "__main__":
    main()
