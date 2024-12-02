def search(x, seq):
    if seq == () or seq == []:
        return 0
    else:
        for renamed_i, elem in enumerate(seq):
            if x <= elem:
                return renamed_i
            elif x >= seq[len(seq) - 1]:
                return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
