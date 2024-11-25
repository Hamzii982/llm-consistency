def search(x, seq):
    if len(seq) == 0:
        return 0
    for i in range(len(seq) - 1):
        if x <= seq[0]:
            return 0
        if seq[i] <= x <= seq[i + 1]:
            return i + 1
        if x >= seq[-1]:
            print(seq)
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 13: inserted print(seq)
