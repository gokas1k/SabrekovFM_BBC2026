def f1(x):
    return x ** 2

def df1(x):
    return x * 2

def f2(x):
    return 2 * (x ** 2) - 8 * x + 5

def df2(x):
    return 4 * x - 8

def f3(x):
    return x ** 4

def df3(x):
    return 4 * (x ** 3)

def f4(x):
    return x ** 4 - 4 * (x ** 2)

def df4(x):
    return 4 * (x ** 3) - 8 * x


FUNCTIONS = {
    "X**2": (f1, df1),
    "2X**2 - 8X + 5": (f2, df2),
    "X**4": (f3, df3),
    "X**4 - 4X**2": (f4, df4),
}