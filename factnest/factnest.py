import random
import os

FACTS_FILE = "facts.txt"

def load_facts():
    # Pre-loaded fun facts
    facts = [
        "Honey never spoils.",
        "Bananas are berries.",
        "The Eiffel Tower can be 15 cm taller during hot days."
    ]
    # Load user-submitted facts if the file exists
    if os.path.exists(FACTS_FILE):
        with open(FACTS_FILE, "r") as f:
            user_facts = [line.strip() for line in f.readlines() if line.strip()]
            facts.extend(user_facts)
    return facts

def save_fact(fact):
    # Append new fact to the facts file
    with open(FACTS_FILE, "a") as f:
        f.write(fact + "\n")

def main():
    facts = load_facts()
    while True:
        print("\n1. Show me a fun fact\n2. Add my own fact\n3. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            print("\n🤓 Fun Fact:", random.choice(facts))
        
        elif choice == "2":
            new_fact = input("Type your fun fact: ").strip()
            if new_fact:
                save_fact(new_fact)
                facts.append(new_fact)
                print("Fact added! Thank you!")
            else:
                print("You didn't enter a fact. Please try again.")
        
        elif choice == "3":
            print("Goodbye, see you next time!")
            break
        
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()