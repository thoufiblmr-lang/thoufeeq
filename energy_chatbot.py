import sys

def display_help():
    """Displays the available commands for the user."""
    print("\n--- Help Menu ---")
    print("You can ask me about:")
    print("1. Status ('Show status', 'power status')")
    print("2. Usage ('Energy usage', 'consumption')")
    print("3. Alerts ('Power outage', 'alerts', 'down')")
    print("4. Renewables ('renewable', 'solar', 'wind')")
    print("5. Help ('help')")
    print("6. Exit ('exit', 'quit')")
    print("-----------------\n")

def process_query(query):
    """
    Processes the user's query using basic string matching.
    Returns True to continue the loop, False to exit.
    """
    # Convert input to lowercase to make matching easier
    query = query.lower()
    
    # Keyword detection using simple if-else logic
    if "status" in query:
        print("\n[Chatbot]: The current power grid status is NORMAL. All systems are operational.\n")
        
    elif "usage" in query or "consumption" in query:
        print("\n[Chatbot]: Current energy usage is at 75% capacity. Peak hours are expected between 6 PM and 9 PM.\n")
        
    elif "outage" in query or "alert" in query or "down" in query:
        print("\n[Chatbot]: ALERT! There is a reported power outage in Sector 4. Estimated time of repair is 2 hours.\n")
        
    elif "renewable" in query or "solar" in query or "wind" in query:
        print("\n[Chatbot]: Currently, 40% of our energy is sourced from renewables (25% Solar, 15% Wind).\n")
        
    elif "help" in query:
        display_help()
        
    elif "exit" in query or "quit" in query:
        print("\n[Chatbot]: Thank you for using the Energy Infrastructure Chatbot. Goodbye!")
        return False # This will break the while loop
        
    else:
        print("\n[Chatbot]: I'm sorry, I didn't understand that. Please type 'help' to see what you can ask me.\n")
    
    return True # Continue the loop

def main():
    """Main function to run the CLI loop."""
    print("==================================================")
    print(" Welcome to the Energy Infrastructure Chatbot ")
    print("==================================================")
    print("Type 'help' for options or 'exit' to close.")
    
    running = True
    
    # Loop so the user can ask multiple questions
    while running:
        try:
            # Get user input
            user_input = input("You: ")
            
            # Check if input is empty
            if user_input.strip() == "":
                continue
                
            # Process the input and update the running status
            running = process_query(user_input)
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\n[Chatbot]: System interrupted. Shutting down. Goodbye!")
            running = False

if __name__ == "__main__":
    main()
