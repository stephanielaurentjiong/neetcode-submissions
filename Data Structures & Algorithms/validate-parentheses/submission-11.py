class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictionary = {
            "]" : "[",
            "}" : "{",
            ")" : "("
        }

        for bracket in s:
            if bracket not in dictionary:
                stack.append(bracket)
                continue
            
            if not stack:
                return False
                
            char = stack.pop()
            if char != dictionary[bracket]:
                return False
    
        return len(stack) == 0

        