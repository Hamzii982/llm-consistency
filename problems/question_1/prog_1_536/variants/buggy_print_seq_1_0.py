def search(x, seq):
    if max(seq) < x:
        return len(seq)
    if x <= min(seq):
        print(seq)
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 9: inserted print(seq)
