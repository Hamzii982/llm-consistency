def search(x, seq):
    print(x)
    if max(seq) < x:
        return len(seq)
    if x <= min(seq):
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(x)
