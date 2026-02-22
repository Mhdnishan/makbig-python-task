def find():
    n=int(input("enter a num"))
    even=0
    odd=0
    i=1
    while i<=n:
        if i%2==0:
            even+=1
        else:
            odd+=1
        i+=1
    return even,odd
print(find())
            
    