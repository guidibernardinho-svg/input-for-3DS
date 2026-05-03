import tkinter as tk
from input import InputController

app = InputController()

root = tk.Tk()
root.title("Input to 3DS")

def connect():
    app.connect()

def press_a():
    app.press_a()

tk.Label(root, text="Input to 3DS").pack()

tk.Button(root, text="Connect", command=connect).pack()
tk.Button(root, text="A Button", command=press_a).pack()

root.mainloop()
