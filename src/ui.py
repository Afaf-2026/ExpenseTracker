class UI:
    def show_menu(self):
        print("Expense Tracker")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Filter by category")
        print("4. Filter by date")
        print("5. Export to CSV")
        print("6. Exit")

    def get_choice(self):
        return input("Enter your choice: ")

    def get_expense(self):
        date = input("Enter date: ")
        amount = input("Enter amount ")
        category = input("Enter category ")
        description = input("Enter description ")
        return [date, amount, category, description]
    
    def get_category(self):
        return input("Enter category: ")
    def get_save_choice(self):
        print("save expense to:")
        print("1. File")
        print("2. Database")
        print("3. Both")
        return input("Enter choice: ")

    def get_date_range(self):
        start_date = input("Enter start date: ")
        end_date = input("Enter end date: ")
        return start_date, end_date
    def show_expense(self, expense):
        print(expense)

    def show_message(self, message):
        print(message)  
    
