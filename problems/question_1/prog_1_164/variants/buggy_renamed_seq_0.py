def search(x, renamed_seq):
    if len(renamed_seq) == 0:
        return 0
    for i in range(len(renamed_seq) - 1):
        if x <= renamed_seq[0]:
            return 0
        if renamed_seq[i] <= x <= renamed_seq[i + 1]:
            return i + 1
        if x >= renamed_seq[-1]:
            return len(renamed_seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
