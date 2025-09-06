"""
TASK: Create a Calculator class.

Requirements:
1. The class should allow basic operations: add, subtract, multiply, divide.
2. Each operation should be a separate method.
3. Handle division by zero gracefully.
4. Allow both integers and floats.

Example Usage:
    calc = Calculator()
    print(calc.add(5, 3))        # 8
    print(calc.divide(10, 0))    # "Error: Division by zero"
"""
#Create a Calculator class
class Calculator:
    def add(self, a, b):
#The class should allow basic operations: add
        return a + b

    def sub(self, a, b):
#The class should allow basic operations: sub
        return a - b

    def mul(self, a, b):
#The class should allow basic operations: mul
        return a * b

    def div(self, a, b):
#The class should allow basic operations: div
        if b == 0:
            return "Error: Division by zero"
        return a / b


calc = Calculator()
print(calc.add(5, 3)) 
print(calc.sub(10, 4))
print(calc.mul(7, 2))
print(calc.div(10, 0))
