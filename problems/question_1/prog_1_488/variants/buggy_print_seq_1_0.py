def search(x, seq):
    l = len(seq)
    for i in range(l):
        print(seq)
        if x <= seq[i]:
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(seq)
