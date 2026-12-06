from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def draw_graph(parent, function, history):

    for widget in parent.winfo_children():
        widget.destroy()

    x_min = min(-10, min(history))
    x_max = max(10, max(history))
    xs = [x_min + (x_max - x_min) * i / 200 for i in range(201)]
    ys = [function(x) for x in xs]

    figure = Figure(figsize=(6, 3))
    ax = figure.add_subplot(111)
    ax.plot(xs, ys)

    history_y = [function(x) for x in history]
    ax.scatter(history, history_y, color="red")

    canvas = FigureCanvasTkAgg(figure, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack()