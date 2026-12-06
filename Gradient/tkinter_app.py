import tkinter as tk
from tkinter import ttk, messagebox
from functions import FUNCTIONS
from algoritm import GradientDescent
from grafik import draw_graph

class TkinterApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.geometry("850x700")
        self.window.title("Gradient")

        title_label = tk.Label(self.window, text = "Визуализатор градиентного спуска")
        title_label.grid(row = 0, column = 0, pady = 8)

        x0_label = tk.Label(self.window, text = "Начальное значение х0:")
        x0_label.grid(row = 1, column = 0, pady = 8)
        self.x0_entry = tk.Entry(self.window)
        self.x0_entry.grid(row = 1, column = 1)

        razmer_shaga = tk.Label(self.window, text = "Размер шага")
        razmer_shaga.grid(row = 2, column = 0, pady = 8)
        self.step_entry = tk.Entry(self.window)
        self.step_entry.grid(row = 2, column = 1, pady = 8)

        max_iteration = tk.Label(self.window, text = "Максимум итераций:")
        max_iteration.grid(row = 3, column = 0, pady = 8)
        self.max_iteration_entry = tk.Entry(self.window)
        self.max_iteration_entry.grid(row = 3, column = 1, pady = 8)

        function = tk.Label(self.window, text = "Функция")
        function.grid(row = 4, column = 0, pady = 8)

        self.result_label = tk.Label(self.window, text = "")
        self.result_label.grid(row = 6, column = 0, pady = 8)

        self.graph = ttk.Frame(self.window)
        self.graph.grid(row = 7, column = 0, columnspan = 2, pady = 8)

        self.function_box = ttk.Combobox(
            self.window,
            values = list(FUNCTIONS),
            state = "readonly"
        )

        self.function_box.grid(row = 4, column = 1, pady = 8)
        self.function_box.current(0)

        run_button = tk.Button(self.window, text = "Запустить", command = self.on_run)
        run_button.grid(row = 5, column = 0, pady = 8)

    def on_run(self):
        try:
            x0 = float(self.x0_entry.get())
            step_entry = float(self.step_entry.get())
            max_iteration = int(self.max_iteration_entry.get())
            if step_entry <= 0 or max_iteration <= 0:
                messagebox.showerror("Ошибка ввода", "Размер шага и количество итераций должны быть положительными числами")
                return
        except ValueError:
            messagebox.showerror("Ошибка ввода", "Начальное значение должно быть числом")
            return
        print(f"{x0}, {step_entry}, {max_iteration}, {self.function_box.get()}")

        selected_function = self.function_box.get()
        f, df = FUNCTIONS[selected_function]
        optimizer = GradientDescent(f, df, x0, step_entry, max_iteration)
        optimizer.run()
        if optimizer.status == "rashoditca":
            self.result_label.config(text="Спуск расходится. Уменьши размер шага.")
            return
        draw_graph(self.graph, f, optimizer.history)
        result_text = f"Аргумент: {optimizer.x}\nЗначение функции: {optimizer.get_value()}\nКоличество итераций: {optimizer.kolvo_iteration}\nСтатус: {optimizer.status}"
        self.result_label.config(text = result_text)
        print(optimizer.x)


    def run(self):
        self.window.mainloop()
        

if __name__ == "__main__":
    app = TkinterApp()
    app.run()