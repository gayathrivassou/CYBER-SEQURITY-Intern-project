import tkinter as tk
from tkinter import messagebox
from zxcvbn import zxcvbn

def analyze_password():
    password = entry_password.get()
    if not password:
        messagebox.showwarning("Warning", "Please enter a password")
        return

    result = zxcvbn(password)
    score = result['score']

    if score <= 1:
        strength = "Weak ❌"
    elif score == 2:
        strength = "Moderate ⚠️"
    else:
        strength = "Strong ✅"

    feedback = "\n".join(result['feedback']['suggestions'])

    label_result.config(
        text=f"Score: {score}\nStrength: {strength}\n\nSuggestions:\n{feedback}"
    )

def generate_wordlist():
    name = entry_name.get()
    dob = entry_dob.get()

    if not name or not dob:
        messagebox.showwarning("Warning", "Enter name and birth year")
        return

    wordlist = [
        name + "123",
        name + dob,
        name + "@123",
        name + "2024",
        name.capitalize() + "!",
        name + "@" + dob,
        name + "_123",
        name + "secure",
        name + "pass",
        name + "#2024"
    ]

    with open("wordlist.txt", "w") as file:
        for word in wordlist:
            file.write(word + "\n")

    messagebox.showinfo("Success", "Wordlist saved!")

root = tk.Tk()
root.title("Password Analyzer 🔐")
root.geometry("400x400")

tk.Label(root, text="Enter Password:").pack()
entry_password = tk.Entry(root, show="*")
entry_password.pack()

tk.Button(root, text="Check Strength", command=analyze_password).pack(pady=10)

label_result = tk.Label(root, text="", justify="left")
label_result.pack()

tk.Label(root, text="Enter Name:").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Enter Birth Year:").pack()
entry_dob = tk.Entry(root)
entry_dob.pack()

tk.Button(root, text="Generate Wordlist", command=generate_wordlist).pack(pady=10)

root.mainloop()