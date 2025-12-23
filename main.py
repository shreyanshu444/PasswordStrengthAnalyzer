import tkinter as tk
from tkinter import messagebox, filedialog

from analyzer import analyze_password
from wordlist import generate_wordlist


def analyze_btn():
    pwd = password_entry.get()
    result = analyze_password(pwd)
    output.delete(1.0, tk.END)
    output.insert(tk.END, result)


def generate_btn():
    global current_wordlist
    current_wordlist = generate_wordlist(
        name_entry.get(),
        pet_entry.get(),
        year_entry.get(),
        keyword_entry.get()
    )

    output.delete(1.0, tk.END)
    output.insert(tk.END, f"Generated {len(current_wordlist)} words\n\n")
    output.insert(tk.END, "\n".join(current_wordlist[:50]))
    output.insert(tk.END, "\n\n(Preview limited to 50 words)")


def export_btn():
    if not current_wordlist:
        messagebox.showerror("Error", "No wordlist generated!")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w") as f:
            for word in current_wordlist:
                f.write(word + "\n")
        messagebox.showinfo("Success", "Wordlist exported!")


# ---------- GUI ----------
root = tk.Tk()
root.title("Password Strength Analyzer & Wordlist Generator")
root.geometry("600x600")

current_wordlist = []

tk.Label(root, text="Password Strength Analyzer", font=("Arial", 14, "bold")).pack()
password_entry = tk.Entry(root, width=40, show="*")
password_entry.pack()
tk.Button(root, text="Analyze Password", command=analyze_btn).pack(pady=5)

tk.Label(root, text="Custom Wordlist Generator", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack()

tk.Label(root, text="Pet Name").pack()
pet_entry = tk.Entry(root, width=30)
pet_entry.pack()

tk.Label(root, text="Birth Year").pack()
year_entry = tk.Entry(root, width=30)
year_entry.pack()

tk.Label(root, text="Keyword").pack()
keyword_entry = tk.Entry(root, width=30)
keyword_entry.pack()

tk.Button(root, text="Generate Wordlist", command=generate_btn).pack(pady=5)
tk.Button(root, text="Export Wordlist", command=export_btn).pack(pady=5)

output = tk.Text(root, height=15, width=70)
output.pack(pady=10)

root.mainloop()
