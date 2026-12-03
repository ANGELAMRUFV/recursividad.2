def xfact (N):
    if N<= 1:
        return 1
    else:
        return N * xfact(N-1)
print (xfact(5))
