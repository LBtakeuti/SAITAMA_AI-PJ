class Calculator:
    """A simple calculator class"""

    def __init__(self):
        self.result = 0

    def add(self, a: float, b: float) -> float:
        """Add two numbers"""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a"""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers"""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Divide a by b"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

class ScientificCalculator(Calculator):
    """Extended calculator with scientific functions"""

    def power(self, base: float, exponent: float) -> float:
        """Calculate base raised to exponent"""
        return base ** exponent

    def square_root(self, n: float) -> float:
        """Calculate square root"""
        if n < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return n ** 0.5

def main():
    calc = ScientificCalculator()
    print(f"2 + 3 = {calc.add(2, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"5 * 6 = {calc.multiply(5, 6)}")
    print(f"15 / 3 = {calc.divide(15, 3)}")
    print(f"2^8 = {calc.power(2, 8)}")
    print(f"√16 = {calc.square_root(16)}")

if __name__ == "__main__":
    main()