def search(renamed_x, seq):
    a = list(enumerate(seq))
    seq = list(seq)
    i = 0
    while i < len(seq):
        if renamed_x < seq[i] and i == 0:
            return 0
        elif renamed_x <= a[i][1] and renamed_x >= a[i - 1][1]:
            return a[i][0]
        elif renamed_x > a[len(seq) - 1][1]:
            return len(seq)
        else:
            i = i + 1
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
