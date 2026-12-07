from PyQt6.QtWidgets import QApplication, QWidget, QFormLayout, QLineEdit, QComboBox, QPushButton, QMessageBox, QLabel, QVBoxLayout, QTableWidget, QTableWidgetItem
from functions import FUNCTIONS
from algoritm import GradientDescent
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from grafik import build_graph
from database import init_db, save_run, load_runs

app = QApplication([])
window = QWidget()
window.setWindowTitle("Gradient Descent Optimizer")
form = QFormLayout(window)

x0_input = QLineEdit()
form.addRow("Начальное значение x0:", x0_input)
step_input = QLineEdit()
form.addRow("Размер шага:", step_input)
max_iter_input = QLineEdit()
form.addRow("Максимум итераций:", max_iter_input)
function_box = QComboBox()
function_box.addItems(list(FUNCTIONS))
form.addRow("Выберите функцию:", function_box)

run_button = QPushButton("Запустить")
form.addRow(run_button)

result_label = QLabel("")
form.addRow("Результат:", result_label)
graph_container = QWidget()
graph_layout = QVBoxLayout(graph_container)
form.addRow(graph_container)

history_table = QTableWidget(0, 7)
history_table.setHorizontalHeaderLabels([
    "Функция", "Начальный х", "Шаг", "Лимит",
    "Итоговый х", "Итераций", "Статус",
])
form.addRow(history_table)

def refresh_history():
    rows = load_runs()
    history_table.setRowCount(len(rows))
    for row_index, row in enumerate(rows):
        for column_index, value in enumerate(row):
            item = QTableWidgetItem(str(value))
            history_table.setItem(row_index, column_index, item)

def on_run():
    try:
        x0 = float(x0_input.text().replace(',', '.'))
        step = float(step_input.text().replace(',', '.'))
        max_iter = int(max_iter_input.text())
    except ValueError:
        QMessageBox.critical(window, "Ошибка ввода", "Проверь начальную точку, шаг и лимит итераций.")
        return None

    if step <= 0 or max_iter <= 0:
        QMessageBox.critical(window, "Ошибка ввода", "Размер шага и количество итераций должны быть положительными числами.")
        return None

    f, df = FUNCTIONS[function_box.currentText()]
    gd = GradientDescent(f, df, x0, step, max_iter)
    gd.run()

    save_run(
    function_box.currentText(),
    x0, step, max_iter,
    gd.x, gd.kolvo_iteration, gd.status,
    )

    refresh_history()

    result_label.setText(
        f"Результат: {gd.x:.6g}\n" 
        f"Итераций: {gd.kolvo_iteration}\n"
        f"Статус: {gd.status}")

    if gd.status == "rashoditca":
        return None

    figure = build_graph(f, gd.history)
    canvas = FigureCanvasQTAgg(figure)
    if graph_layout.count() > 0:
        old_item = graph_layout.takeAt(0)
        old_item.widget().deleteLater()

    graph_layout.addWidget(canvas)

run_button.clicked.connect(on_run)

init_db()

refresh_history()

window.show()

app.exec()