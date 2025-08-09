import os
import json
import random
import tkinter as tk
from tkinter import messagebox


# Function to map shortened role input to full role name
def map_role(short_role):
    role_mapping = {
        "H": "Hunter",
        "L": "Lookout",
        "S": "Scout"
    }
    return role_mapping.get(short_role)


# Function to map shortened event input to full event name
def map_event(short_event):
    event_mapping = {
        "Chance Meeting": "Chance Meeting",
        "Despair": "Despair",
        "Ill Choices": "Ill Choices",
        "Joyful Sight": "Joyful Sight",
        "Mishap": "Mishap",
        "Short Cut": "Short Cut",
        "Terrible Misfortune": "Terrible Misfortune"
    }
    return event_mapping.get(short_event)


# Function to get file path based on input
def get_file_path(role, event, folder="Rollable Tables For Journey Events/"):
    # Construct file name in the format "Event Role.txt", e.g., "Joyful Sight Hunter.txt"
    file_name = f"{event} {role}.txt"
    return os.path.join(folder, file_name)


# Function to load JSON and retrieve a random name entry
def get_random_event(file_path):
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            items = data.get("items", {})
            if items:
                # Choose a random entry from the items dictionary
                random_item = random.choice(list(items.values()))
                return random_item.get("name", "Unknown Event")
            else:
                return "No items found in this event file."
    except FileNotFoundError:
        return "File not found. Please check your role and event input."
    except json.JSONDecodeError:
        return "Error decoding JSON file. Please ensure the file format is correct."


# Function to handle the event result display in the UI
def display_event_result():
    role_input = role_var.get()
    event_input = event_var.get()

    # Map inputs to full names
    role = map_role(role_input)
    event = map_event(event_input)

    # Check if valid selection
    if not role or not event:
        messagebox.showerror("Error", "Please select a valid role and event.")
        return

    # Get file path
    file_path = get_file_path(role, event)

    # Get a random event from the file and show result in a messagebox
    event_name = get_random_event(file_path)
    messagebox.showinfo("Event Result", f"Event result: {event_name}")


# Set up the main application window
app = tk.Tk()
app.title("Journey Event Selector")
app.geometry("400x200")

# Set up variables and labels for dropdowns
role_var = tk.StringVar()
event_var = tk.StringVar()

tk.Label(app, text="Select Role (Hunter; Lookout; Scout):").pack(pady=5)
role_menu = tk.OptionMenu(app, role_var, "H", "L", "S")
role_menu.pack(pady=5)

tk.Label(app, text="Select Event:").pack(pady=5)
event_menu = tk.OptionMenu(app, event_var, "Chance Meeting", "Despair", "Ill Choices", "Joyful Sight", "Mishap", "Short Cut", "Terrible Misfortune")
event_menu.pack(pady=5)

# Add button to trigger the event result display
result_button = tk.Button(app, text="Get Event Result", command=display_event_result)
result_button.pack(pady=20)

# Run the application
app.mainloop()
