class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", "-", "*", "/"]

        for char in tokens:
            if char in operators:
                num1 = stack.pop()
                num2 = stack.pop()
                if char == "+":
                    num = num1 + num2
                elif char == "-":
                    num = num2 - num1
                elif char == "*":
                    num = num2 * num1
                elif char == "/":
                    num = int(num2 / num1)
                stack.append(num)
            
            else:
                stack.append(int(char))

        return stack[0]