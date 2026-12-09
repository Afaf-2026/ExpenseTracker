import json
import csv

class FileManager:
    def save_expenses(self, expenses):
        with open("expenses.json", "w") as file:
            json.dump(expenses, file)

    def load_expenses(self):
        try:
            with open("expenses.json", "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []    
    
    def export_csv(self, expenses):
            with open("expenses.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Amount", "Category", "Description"])
                writer.writerows(expenses)

