def search(x, seq):
    a = list(enumerate(seq))
    seq = list(seq)
    renamed_i = 0
    while renamed_i < len(seq):
        if x < seq[renamed_i] and renamed_i == 0:
            return 0
        elif x <= a[renamed_i][1] and x >= a[renamed_i - 1][1]:
            return a[renamed_i][0]
        elif x > a[len(seq) - 1][1]:
            return len(seq)
        else:
            renamed_i = renamed_i + 1
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
