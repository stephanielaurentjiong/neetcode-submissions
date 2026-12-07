class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numStack = []
        
        for token in tokens:
            # 12 -> True
            # -12 -> True
            # +/*- -> false
            if token.lstrip('-').isdigit():
                numStack.append(int(token))
            else:
                second = numStack.pop()
                first = numStack.pop()
                result = 0
             
                if token == "+":
                    result = first + second
                elif token == "-":
                    result = first - second
                elif token == "*":
                    result = first * second
                else:
                    result = int(first / second)
                
                numStack.append(result)
            
        return numStack[-1]
            

        # ["1","2","+","3","*","4","-"]
        # numStack = [9 4]
        # second = 4
        # first = 9
        # result = 9 - 4 = 5


        # return if numStack[0] is integer, return it. Otherwise, -1?
        