class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        a=[]
        for i in tokens:
            if i=="+":
                a.append(a.pop() +a.pop())
            elif i=="-":
                f,s=a.pop(),a.pop()
                a.append(s-f)
            elif i=="*":
                a.append(a.pop()*a.pop())
            elif i=="/":
                f,s=a.pop(),a.pop()
                a.append(int(s/f))                
            else:
                a.append(int(i))
        return a[0]

