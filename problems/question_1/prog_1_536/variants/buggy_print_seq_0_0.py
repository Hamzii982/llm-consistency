def search(x, seq):
    if max(seq) < x:
        print(seq)
        return len(seq)
    if x <= min(seq):
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 9: inserted print(seq)
