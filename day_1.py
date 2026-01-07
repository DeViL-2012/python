class stack:
    def __init__(self):
        self.ls=list()
    def push(self,val):
        self.ls.append(val)
    def pop(self):
        if not self.empty():
            self.ls.pop()
    def top(self):
        if not self.empty():
            return self.ls[-1]
    def empty(self):
        return len(self.ls)==0
    
s=stack()

s.push(10)
s.push(20)
s.push(30)

while not s.empty():
    print(s.top(),end=" ")
    s.pop()
    
print()

