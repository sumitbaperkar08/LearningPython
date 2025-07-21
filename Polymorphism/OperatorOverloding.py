class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def showNo(self):
        print(f"{self.real}i + {self.imag}j")
    
    def __add__(self, other):
        print("Adding two complex numbers")
        return Complex(self.real + other.real, self.imag + other.imag)

N1 = Complex(2, 3)
N2 = Complex(4, 5)

N3 = N1 + N2
N3.showNo()