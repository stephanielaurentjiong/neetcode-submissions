class MinStack:

    def __init__(self):
        self.mystack = []
        self.minNum = []

    def push(self, val: int) -> None:
        # Append to the stacd
        self.mystack.append(val)

        # Take the latest mininum value on the previous level
        minValue = float('inf')
        if len(self.minNum) > 0:
            minValue = self.minNum[-1]
     

        # Compare if the latest minimum value is greater than the current val,
        # Add current val to the current minimum value level.
        if minValue > val:
            self.minNum.append(val)
        else:
            self.minNum.append(minValue)
        
        
    def pop(self) -> None:
        if len(self.mystack) > 0:
            self.mystack.pop()
            self.minNum.pop()
         

    def top(self) -> int:
        if len(self.mystack) > 0:
            return self.mystack[-1]
        

    def getMin(self) -> int:
        if len(self.minNum) > 0:
            return self.minNum[-1]
        else:
            return

        
