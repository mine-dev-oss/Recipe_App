import tkinter as tk
from random import choice

def dispLabel():
    kuji = ["グー", "チョキ", "パー"]
    lbl.configure(text=choice(kuji))

root = tk.Tk()
root.geometry("200x100")

lbl = tk.Label(text="じゃんけん")
btn = tk.Button(text="PUSH", command=dispLabel)
frame = tk.Frame(root)


lbl.pack()
btn.pack()
frame.pack()
tk.mainloop()