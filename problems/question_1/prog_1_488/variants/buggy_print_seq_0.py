def search(x, seq):
    print(seq)
    l = len(seq)
    for i in range(l):
        if x <= seq[i]:
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(seq)
