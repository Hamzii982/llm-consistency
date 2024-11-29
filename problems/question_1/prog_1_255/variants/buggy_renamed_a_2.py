def search(x, seq):
    renamed_a = list(enumerate(seq))
    seq = list(seq)
    i = 0
    while i < len(seq):
        if x < seq[i] and i == 0:
            return 0
        elif x <= renamed_a[i][1] and x >= renamed_a[i - 1][1]:
            return renamed_a[i][0]
        elif x > renamed_a[len(seq) - 1][1]:
            return len(seq)
        else:
            i = i + 1
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed a to renamed_a
