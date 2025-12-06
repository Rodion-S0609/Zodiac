import tkinter as tk
from tkinter import messagebox

class ZodiacView:

    def __init__(self, root):
        self.root = root
        root.title("Знак Зодиака (MVC)")
        root.geometry("400x500")
        root.configure(bg="#f2f2f2")

        self.day_entry = self._add_labeled_entry("День:")
        self.month_entry = self._add_labeled_entry("Месяц:")
        self.year_entry = self._add_labeled_entry("Год:")

        self.button = tk.Button(root, text="Показать знак", font=("Arial", 14))
        self.button.pack(pady=20)

        self.img_label = tk.Label(root, bg="#f2f2f2")
        self.img_label.pack(pady=20)

    def _add_labeled_entry(self, text):
        tk.Label(self.root, text=text, bg="#f2f2f2", font=("Arial", 14)).pack()
        entry = tk.Entry(self.root, font=("Arial", 14))
        entry.pack()
        return entry

    def show_image(self, path):
        try:
            img = tk.PhotoImage(file=path)
            self.img_label.config(image=img)
            self.img_label.image = img
        except:
            messagebox.showerror("Ошибка", f"Файл {path} не найден")

    def show_error(self, msg):
        messagebox.showerror("Ошибка", msg)
