def search(x, seq):
    l = len(seq)
    for i in range(l):
        if x <= seq[i]:
            print(seq)
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(seq)
