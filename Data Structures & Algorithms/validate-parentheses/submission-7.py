class Solution:
    def isValid(self, s: str) -> bool:
        openStack = []
        pairs = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in "([{":
                openStack.append(c)
            elif c in pairs and openStack and openStack[-1] == pairs.get(c):
                openStack.pop()
            else:
                return False

        return not openStack