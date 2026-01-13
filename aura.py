import datetime
import platform
import os

memory = []

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print("=" * 40)
    print(" A U R A  —  Personal AI Assistant ")
    print("=" * 40)

def help_menu():
    print("""
Commands:
  help        → show this menu
  time        → current time
  date        → current date
  calc        → calculator
  system      → system information
  remember    → store a note
  recall      → show saved notes
  clear       → clear screen
  exit        → quit
""")

def calculator():
    try:
        expr = input("Enter expression: ")
        result = eval(expr)
        print("Result:", result)
    except:
        print("Invalid expression.")

def system_info():
    print("System:", platform.system())
    print("Release:", platform.release())
    print("Machine:", platform.machine())

def main():
    clear()
    banner()
    help_menu()

    while True:
        cmd = input("\nAURA > ").lower()

        if cmd == "help":
            help_menu()
        elif cmd == "time":
            print("Time:", datetime.datetime.now().strftime("%H:%M:%S"))
        elif cmd == "date":
            print("Date:", datetime.datetime.now().strftime("%Y-%m-%d"))
        elif cmd == "calc":
            calculator()
        elif cmd == "system":
            system_info()
        elif cmd == "remember":
            note = input("What should I remember? ")
            memory.append(note)
            print("Noted.")
        elif cmd == "recall":
            if not memory:
                print("No memories saved.")
            else:
                for i, m in enumerate(memory, 1):
                    print(f"{i}. {m}")
        elif cmd == "clear":
            clear()
            banner()
        elif cmd == "exit":
            print("Goodbye.")
            break
        else:
            print("Unknown command. Type 'help'.")

if __name__ == "__main__":
    main()
