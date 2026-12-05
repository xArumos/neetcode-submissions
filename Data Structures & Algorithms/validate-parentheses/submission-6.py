class Solution:
    def isValid(self, s: str) -> bool:
        openStack = []

        for c in s:
            if c in "([{":
                openStack.append(c)
            elif openStack and c == "]" and openStack[-1] == "[":
                openStack.pop()
            elif openStack and c == ")" and openStack[-1] == "(":
                openStack.pop()
            elif openStack and c == "}" and openStack[-1] == "{":
                openStack.pop()
            else:
                return False

        if not openStack:
            return True
        else:
            return False