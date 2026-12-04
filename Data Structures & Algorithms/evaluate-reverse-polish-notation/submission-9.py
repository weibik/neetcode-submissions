from operator import add, sub, mul

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {
            "+": add,
            "-": sub,
            "*": mul,
            "/": lambda a, b: int(a / b),
        }

        for token in tokens:
            if token in operators:
                right = stack.pop()
                left = stack.pop()
                stack.append(operators[token](left, right))
            else:
                stack.append(int(token))

        return stack.pop()