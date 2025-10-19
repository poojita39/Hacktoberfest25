class Fibonacci:
    def __init__(self, limit):
        self.a, self.b, self.limit = 0, 1, limit
    def __iter__(self): return self
    def __next__(self):
        if self.a > self.limit: raise StopIteration
        v = self.a
        self.a, self.b = self.b, self.a + self.b
        return v

for n in Fibonacci(100):
    print(n, end=" ")
