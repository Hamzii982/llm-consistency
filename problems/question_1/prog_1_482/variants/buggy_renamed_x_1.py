def search(renamed_x, seq):
    if seq == []:
        return 0
    else:
        for i, elem in enumerate(seq):
            if renamed_x < elem:
                return i
            elif renamed_x == elem:
                return i
            elif i == len(seq) - 1:
                return i + 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
