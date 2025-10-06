def hello_world():
    """Test function for Serena MCP"""
    return "Hello from Serena!"

def calculate_sum(a, b):
    """Calculate sum of two numbers"""
    return a + b

class TestClass:
    def __init__(self):
        self.value = 42

    def get_value(self):
        return self.value

if __name__ == "__main__":
    print(hello_world())
    print(calculate_sum(10, 20))
    test = TestClass()
    print(test.get_value())