def search(x, seq):
    if max(seq) < x:
        print(x)
        return len(seq)
    if x <= min(seq):
        return 0


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 9: inserted print(x)
