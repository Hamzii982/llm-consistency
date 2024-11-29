def search(renamed_x, seq):
    if len(seq) == 0:
        return 0
    for i in range(len(seq) - 1):
        if renamed_x <= seq[0]:
            return 0
        if seq[i] <= renamed_x <= seq[i + 1]:
            return i + 1
        if renamed_x >= seq[-1]:
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
