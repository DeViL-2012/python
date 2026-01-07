str="{[()]}"
stack=[]
for i in str:
    #print(i)
    if i=='{' or i=='(' or i=='[':
        stack.append(i)
    elif stack==0:
        print("string is invalid")
if i=='}' or i==')' or i==']':
    stack.pop()
elif stack!=0:
    print(" not valid parenthisis")
        
if stack==0:
    print(stack)
        
