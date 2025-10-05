import tkinter as tk
from tkinter import scrolledtext

# Simple reply function
def get_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input:
        return "Hi! How can I help you?"
    elif "bye" in user_input:
        return "bye! Have a great day!"
    elif "name" in user_input:
        return "I am your simple chatbot."
    elif "parent of chatbot" in user_input:
        return "Gajendra Kharwar"
    else:
        return "Sorry, I didn't understand that."

# Send button ka kaam
def send():
    user_input = entry.get()
    if user_input.strip() != "":
        chat_area.insert(tk.END, "You: " + user_input + "\n")
        response = get_response(user_input)
        chat_area.insert(tk.END, "Bot: " + response + "\n\n")
        entry.delete(0, tk.END)

# Window create
root = tk.Tk()
root.title("Chatbot")
root.geometry("400x500")

# Chat history area
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=50, height=20, font=("Arial", 10))
chat_area.pack(pady=10)

# Entry box
entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(side=tk.LEFT, padx=10, pady=10)

# Send button
send_button = tk.Button(root, text="Send", command=send)
send_button.pack(side=tk.LEFT)

root.mainloop()
