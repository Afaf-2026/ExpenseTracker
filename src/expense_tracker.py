from datetime import datetime
from file_manager import FileManager
from ui import UI
import yaml
from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper
class ExpenseTracker:
    def __init__(self, config_filename):
        with open(config_filename) as file:
            config = yaml.safe_load(file)

        self.file_manager = FileManager(
            config["files"]["json_filename"],
            config["files"]["csv_filename"]
        )

        self.expenses = self.file_manager.load_expenses()
        self.ui = UI()  
        self.db = MySQLPersistenceWrapper(config)

    def run(self):
        while True:
            self.ui.show_menu()
            choice = self.ui.get_choice()

            if choice == "1":
                expense = self.ui.get_expense()
                save_choice = self.ui.get_save_choice()

                if save_choice in ("1", "3"):
                    self.expenses.append(expense)
                    self.file_manager.save_expenses(self.expenses)

                if save_choice in ("2", "3"):
                    category_id = self.db.get_category_id(expense[2])

                    if category_id is None:
                        self.db.add_category(expense[2])
                        category_id = self.db.get_category_id(expense[2])

                    db_date = datetime.strptime(
                        expense[0], "%m/%d/%Y"
                    ).strftime("%Y-%m-%d")

                    self.db.add_expense(
                        db_date,
                        expense[1],
                        category_id,
                        expense[3]
                    )

                    self.ui.show_message("Expense added")
            elif choice == "2":
                for expense  in self.expenses:
                    self.ui.show_expense(expense)

                  


            elif choice == "3":
                category = self.ui.get_category()   

                for expense in self.expenses:
                    if expense[2].lower() == category.lower():
                        self.ui.show_expense(expense) 

            elif choice == "4":
                start_date, end_date = self.ui.get_date_range()

                start = datetime.strptime(start_date, "%m/%d/%Y")
                end = datetime.strptime(end_date, "%m/%d/%Y")

                for expense in self.expenses:
                    expense_date = datetime.strptime(expense[0], "%m/%d/%Y")

                    if start <= expense_date <= end:
                        self.ui.show_expense(expense)

            elif choice == "5":
                self.file_manager.export_csv(self.expenses)
                self.ui.show_message("Expenses exported to CSV") 

            elif choice == "6":
                self.ui.show_message("Goodbaye")
                break
            else:
                self.ui.show_message("Invalid choice")            
