def search(x, seq):
    if max(seq) < x:
        return len(seq)
    if x <= min(seq):
        return 0
    print(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 5: inserted print(seq)
