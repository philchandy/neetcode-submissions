class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = set(['+','*','-','/'])
        for char in tokens:
            if char in operands:
                if char == '+':
                    stack.append(stack.pop()+stack.pop())
                elif char == '-':
                    x = stack.pop()
                    y = stack.pop()
                    stack.append(y-x)
                elif char == '*':
                    stack.append(stack.pop() * stack.pop())
                else:
                    x = stack.pop()
                    y = stack.pop()
                    stack.append(int(y/x))
            else:
                stack.append(int(char))
        return stack.pop()