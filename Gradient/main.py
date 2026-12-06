from functions import f2, df2
from algoritm import GradientDescent

optimizer = GradientDescent(f2, df2, 5, 0.1, 1000)

optimizer.run()

print("Аргумент:", optimizer.x)
print("Значение функции:", optimizer.get_value())
print("Количество итераций:", optimizer.kolvo_iteration)
print("Статус:", optimizer.status)