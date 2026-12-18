import math


class Value:
    def __init__(self, data, label="", children=(), op=""):
        self.data = data
        self.grad = 0.0
        self.backward_closure = lambda: None
        self.label = label
        self.prev = set(children)
        self.op = op

    def __repr__(self) -> str:
        return f"Value(label = {self.label}, data={self.data})"

    def __add__(self, other):
        out = Value(self.data + other.data, "", (self, other), "+")

        def backward():
            self.grad += 1.0 * out.grad
            other.grad += 1.0 * out.grad

        out.backward_closure = backward
        return out

    def __mul__(self, other):
        out = Value(self.data * other.data, "", (self, other), "*")

        def backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad

        out.backward_closure = backward
        return out

    def tanh(self):
        x = self.data
        t = (math.exp(2 * x) - 1) / (math.exp(2 * x) + 1)
        out = Value(t, "tanh", (self,))

        def backward():
            self.grad += (1 - t**2) * out.grad

        out.backward_closure = backward
        return out

    def print(self, level=0):
        s = "    " * level

        if self.label:
            s += " | " + self.label

        s += " | data = " + str(self.data)
        s += " | grad = " + str(self.grad)

        if self.op:
            s += " | op = " + self.op

        print(s)

        for child in self.prev:
            child.print(level + 1)

    def topo_sort(self, value):
        topo = []
        visited = set()

        def build_topo(v):
            if v not in visited:
                visited.add(v)

                for child in v.prev:
                    build_topo(child)

                topo.append(v)

        build_topo(value)
        return topo

    def backward(self):
        values = self.topo_sort(self)
        for v in reversed(values):
            v.backward_closure()


a = Value(2.0, "a")
b = Value(-3.0, "b")
c = Value(10.0, "c")

e = a * b
e.label = "e"

d = e + c
d.label = "d"

f = Value(-2.0, "f")

L = d * f
L.label = "L"
L.grad = 1.0

L.print()

L.backward()

print()
L.print()
