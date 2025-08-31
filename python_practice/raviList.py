def ravi(a):
    for x in range(len(a)-1):
        if(a[x]%2==1):
            a[x]+=a[x+1]
        else:
            a[x] = a[x-1]+x
    print(a)
l = [5,7,8,3,4,9]
print(l)
ravi(l)
print(l)