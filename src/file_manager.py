import json
import csv

class FileManager:
    def __init__(self, json_filename, csv_filename):
        self.json_filename = json_filename
        self.csv_filename = csv_filename
    
    def save_expenses(self, expenses):
        with open(self.json_filename, "w") as file:
            json.dump(expenses, file)

    def load_expenses(self):
        try:
            with open(self.json_filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []    
    
    def export_csv(self, expenses):
            with open(self.csv_filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Date", "Amount", "Category", "Description"])
                writer.writerows(expenses)

