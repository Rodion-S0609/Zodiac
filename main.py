import tkinter as tk
from model import ZodiacModel
from view import ZodiacView
from controller import ZodiacController

root = tk.Tk()

model = ZodiacModel()
view = ZodiacView(root)
controller = ZodiacController(model, view)

root.mainloop()
