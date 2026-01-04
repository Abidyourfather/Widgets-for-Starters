# Import necessary libraries
from tkinter import *
from datetime import date

# Crwate Window
window = Tk()
window.title("Getting Started with widgets")
window.geometry("400x300")

# Add windegts
# Add Label
lbl = Label(text="Hey There!", fg="white", bg="#EEA51F", height=1, width=300)
lbl.pack()
# Add Label for getting name as input from user
# Use entry Widget to create a text box for user to enter details
name_lbl = Label(text="Text full Name", bg="#3895D3")
name_entry = Entry()
name_lbl.pack()
name_entry.pack()


# Function to display a Message
def display():
    # Read input given by user
    name = name_entry.get()
    # Declaring a global variable 
    # to make it accessible anywhere in the program
    global Message
    message = "Welcome to the Application! \nToday's date is:"
    greet = f"Hello {name} \n"
    # Display details in a text box
    # Specify where to add the details inside the text box 
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

# Add button and give value of command as name of the function
# Press button, display function wil be called automatically
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg="white")
btn.pack()

# Add a text widget to dispaly information/messages
text_box = Text(height=3)
text_box.pack()

# Star the GUI event loop
window.mainloop()