def search(x, seq):
    if max(seq) < x:
        return len(seq)

    if x <= min(seq):
        return 0


# Driver Code Starts
# Driver Code Ends
