import sys
from expense_tracker import ExpenseTracker

def main():
    if len(sys.argv) < 2:
        print("Usage: python scr/main.py <config_file>")
        return
    
    tracker = ExpenseTracker(sys.argv[1])
    tracker.run()

if __name__ == "__main__": 
    main()   