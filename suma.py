def xsum(n):
    if n ==0:
        return 0
    else:
        return n + xsum(n-1)
print(xsum(5))