class Value:
    def __init__(self, data, label="", children=(), op=""):
        self.data = data
        self.label = label
        self.prev = set(children)
        self.op = op

    def __repr__(self) -> str:
        return f"Value(data={self.data})"

    def __add__(self, other):
        return Value(self.data + other.data, "", (self, other), "+")

    def __mul__(self, other):
        return Value(self.data * other.data, "", (self, other), "*")

    def print(self, level=0):
        if self.label:
            print(f"{'  ' * level}{self.label}: {self.data} {self.op}")
        else:
            print(f"{'  ' * level}{self.data} {self.op}")

        for child in self.prev:
            child.print(level + 1)


a = Value(2.0)
b = Value(4.0)
c = a + b

c.print()
