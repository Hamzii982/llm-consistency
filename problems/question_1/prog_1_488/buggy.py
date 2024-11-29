def search(x, seq):
    l = len(seq)
    for i in range(l):
        if x <= seq[i]:
            break
    return i


# Driver Code Starts
# Driver Code Ends
