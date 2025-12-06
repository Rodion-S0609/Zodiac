class ZodiacController:

    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.view.button.config(command=self.on_click)

    def on_click(self):
        try:
            d = int(self.view.day_entry.get())
            m = int(self.view.month_entry.get())
            y = int(self.view.year_entry.get())
            self.model.validate_date(d, m, y)
        except:
            self.view.show_error("Некорректная дата")
            return

        sign = self.model.get_sign(d, m)
        self.view.show_image(f"./img/{sign}.png")
