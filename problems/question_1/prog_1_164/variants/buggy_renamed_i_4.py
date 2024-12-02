def search(x, seq):
    if len(seq) == 0:
        return 0
    for renamed_i in range(len(seq) - 1):
        if x <= seq[0]:
            return 0
        if seq[renamed_i] <= x <= seq[renamed_i + 1]:
            return renamed_i + 1
        if x >= seq[-1]:
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
