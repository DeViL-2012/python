class solution:
    def reverse(self, x):
        flag=True
        if x<0:
            flag=False
            x=x*-1
        rev=0
        while(x!=0):
            r=x%10
            rev=rev*10+r
            x=x//10
        if rev>2**31-1:
            return 0
        if flag==False :
            return rev*-1
        else:
            return rev
    
sol=solution()
main=sol.reverse(32456789)   
print(main) 

        
      