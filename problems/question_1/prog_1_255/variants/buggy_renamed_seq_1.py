def search(x, renamed_seq):
    a = list(enumerate(renamed_seq))
    renamed_seq = list(renamed_seq)
    i = 0
    while i < len(renamed_seq):
        if x < renamed_seq[i] and i == 0:
            return 0
        elif x <= a[i][1] and x >= a[i - 1][1]:
            return a[i][0]
        elif x > a[len(renamed_seq) - 1][1]:
            return len(renamed_seq)
        else:
            i = i + 1
    return renamed_seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
