import math

class GradientDescent:
    def __init__(self, f, df, x0, razmer_shaga, max_iteration, epsilon = 1e-6):
        self.f = f
        self.df = df
        self.x0 = x0
        self.razmer_shaga = razmer_shaga
        self.max_iteration = max_iteration
        self.x = x0
        self.kolvo_iteration = 0
        self.history = [x0]
        self.epsilon = epsilon
        self.status = "ready"

    def step(self):
        if (self.kolvo_iteration >= self.max_iteration):
            self.status = "limit_iteration"
            return False
        
        try:
            gradient = self.df(self.x)
        

            if abs(gradient) < self.epsilon:
                self.status = "dovolno_blizko"
                return False

            self.status = "running"

            new_x = self.x - self.razmer_shaga * gradient

        except OverflowError:
            self.status = "rashoditca"
            return False
        
        if not math.isfinite(new_x):
            self.status = "rashoditca"
            return False

        self.x = new_x
        self.kolvo_iteration += 1
        self.history.append(self.x)

        return True

    def reset(self):
        self.x = self.x0
        self.kolvo_iteration = 0
        self.history.clear()
        self.history.append(self.x0)
        self.status = "ready"

    def run(self):

        while self.step():
            pass
        return self.x

    def get_value(self):
        return self.f(self.x)
