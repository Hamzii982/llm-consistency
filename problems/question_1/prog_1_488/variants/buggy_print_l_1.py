def search(x, seq):
    l = len(seq)
    print(l)
    for i in range(l):
        if x <= seq[i]:
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(l)
