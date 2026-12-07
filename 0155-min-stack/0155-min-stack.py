class MinStack:
    def __init__(self):
        self.a=[]
        self.b=[]
    def push(self, value: int) -> None:
        self.a.append(value)
        if not self.b :
            self.b.append(value)
        else:
            if value<self.b[-1]:
                self.b.append(value) 
            else:
                self.b.append(self.b[-1])
    def pop(self) -> None:
        self.a.pop()
        self.b.pop()
    def top(self) -> int:
        return self.a[-1]
    def getMin(self) -> int:
        return self.b[-1]
        