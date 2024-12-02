def search(x, seq):
    if seq == []:
        return 0
    else:
        for renamed_i, elem in enumerate(seq):
            if x < elem:
                return renamed_i
            elif x == elem:
                return renamed_i
            elif renamed_i == len(seq) - 1:
                return renamed_i + 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
