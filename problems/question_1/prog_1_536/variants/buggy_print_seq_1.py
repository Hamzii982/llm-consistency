def search(x, seq):
    if max(seq) < x:
        return len(seq)
    print(seq)
    if x <= min(seq):
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 5: inserted print(seq)
