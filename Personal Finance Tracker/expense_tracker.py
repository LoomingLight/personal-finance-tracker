def main():
    print("💰 Welcome to the Expense Tracker!")
    expense_file_path = "expenses.csv"
    budget = 20000.0
    print(f"🎯 Your budget is set to: ₱{budget:.2f}")

    # 🗓️ Calculate daily budget (assuming 30 days in a month)
    daily_budget = budget / 30
    print(f"📅 Your daily budget is: ₱{daily_budget:.2f} per day")

    # Get user input and process expenses here
    expense = get_user_expense()
    print(f"📝 Recorded Expense: {expense}")

    # Write expenses to a file or database
    save_user_expense_to_file(expense, expense_file_path)

    # Display summary of expenses
    summarize_expense(expense_file_path, budget, daily_budget)

    pass


def get_user_expense():
    print("\n🧾 Enter expense details:")
    expense_name = input("💡 Expense Name: ")
    expense_amount = float(input("💵 Expense Amount (₱): "))
    print(f"✅ Recorded Expense {expense_name}, ₱{expense_amount:.2f}")

    expense_category = [
        "🍽️ Food",
        "🚌 Transport",
        "💡 Utilities",
        "🎮 Entertainment",
        "🛍️ Other"
    ]

    while True:
        print("\n📂 Select Expense Category:")
        for idx, category in enumerate(expense_category, start=1):
            print(f"{idx}. {category}")
        category_choice = int(input("👉 Enter the number corresponding to the category: "))
        if 1 <= category_choice <= len(expense_category):
            selected_category = expense_category[category_choice - 1]
            print(f"✅ Selected Category: {selected_category}")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")

    return {
        "name": expense_name,
        "category": selected_category,
        "amount": expense_amount
    }


def save_user_expense_to_file(expense, expense_file_path: str):
    print(f"\n💾 Saving expense to file: (expense: {expense}) to (path: {expense_file_path})")
    with open(expense_file_path, 'a', encoding='utf-8') as f:
        f.write(f"{expense['name']},{expense['category']},{expense['amount']}\n")
    print("✅ Expense successfully saved!")


def summarize_expense(expense_file_path="expenses.csv", budget=0.0, daily_budget=0.0):
    print("\n📊 Summary of expenses:")
    expenses: list = []

    try:
        with open(expense_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                stripped_line = line.strip()
                if not stripped_line:
                    continue
                expense_name, expense_category, expense_amount = stripped_line.split(',')
                try:
                    expense_amount = float(expense_amount)
                except ValueError:
                    expense_amount = 0.0
                expenses.append({
                    "name": expense_name,
                    "category": expense_category,
                    "amount": expense_amount
                })
    except FileNotFoundError:
        print(f"⚠️ No expense file found at {expense_file_path}")
        return

    amount_by_category = {}
    for expense in expenses:
        key = expense["category"]
        amount_by_category.setdefault(key, 0.0)
        amount_by_category[key] += expense["amount"]

    print("\n📁 Total by category:")
    for category, total in amount_by_category.items():
        print(f"   {category}: ₱{total:.2f}")

    overall_total = sum(amount_by_category.values())
    print(f"\n💸 Overall Total Expenses: ₱{overall_total:.2f}")

    remaining_budget = budget - overall_total
    print(f"🎯 Monthly Budget Remaining: ₱{remaining_budget:.2f}")

    if remaining_budget >= 0:
        print("✅ You are within your monthly budget!")
    else:
        print(f"❌ You are over budget by ₱{abs(remaining_budget):.2f}")

    # 🧮 Estimate days left and daily allowance
    days_in_month = 30
    expenses_per_day = overall_total / days_in_month
    remaining_daily_budget = daily_budget - expenses_per_day

    print(f"\n📅 Average Daily Spending: ₱{expenses_per_day:.2f}")
    print(f"💡 Recommended Daily Limit: ₱{daily_budget:.2f}")

    if remaining_daily_budget >= 0:
        print(f"✅ You are under your daily target by ₱{remaining_daily_budget:.2f} per day.")
    else:
        print(f"⚠️ You are exceeding your daily target by ₱{abs(remaining_daily_budget):.2f} per day!")


if __name__ == "__main__":
    main()
