def search(x, renamed_seq):
    if renamed_seq == []:
        return 0
    else:
        for i, elem in enumerate(renamed_seq):
            if x < elem:
                return i
            elif x == elem:
                return i
            elif i == len(renamed_seq) - 1:
                return i + 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
