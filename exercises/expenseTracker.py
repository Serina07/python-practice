# Expense Tracker

# create an empty list to store expenses
expense_list = []
# available categories for expenses
categories = ["Food", "Utilities", "Entertainment", "Transportation", "Healthcare"]

# function to add an expense to the existing category
def addExpense(category, amount):
  category = category.strip().title()
  if category in categories:
    try:
      amount = float(amount)
      expense_list.append((category, amount))
      print(f"Expense of {amount} has been addeed to {category}.")
    except ValueError:
      print("Invalid amount. Please enter a valid number.")
  else:
      print("Invalid category. Please enter an existing category.")
      
  
# function to request the total expense for a specified category
def totalExpense(category):
  category = category.strip().title()
  if category not in categories:
      print("Invalid category. Please enter an existing category.")
      return
  
  total = sum(amount for cat, amount in expense_list if cat == category)
  print(f"Total expense for {category} is: {total}")


# function to request the average expense for each category
def avgExpense():
   if not expense_list:
      print("No expenses recorded yet.")
      return
   for category in categories:
      category_expenses = [amount for cat, amount in expense_list if cat == category]
      if category_expenses:
         avg = sum(category_expenses) / len(category_expenses)
      else:
         avg = 0
      print(f"Average expense for {category} is: {avg:.2f}")

# main loop to run the program
def main():
  while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. Total Expense for a Category")
    print("3. Average Expense for Each Category")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
      category = input("Enter the category (Food, Utilities, Entertainment, Transportation, Healthcare): ")
      amount = input("Enter the amount: ")
      addExpense(category, amount)
    elif choice == "2":
      category = input("Enter the category (Food, Utilities, Entertainment, Transportation, Healthcare): ")
      totalExpense(category)
    elif choice == "3":
      avgExpense()
    elif choice == "4":
      print("Exiting the program.")
      break
    else:
      print("Invalid choice. Please try again.")
main()