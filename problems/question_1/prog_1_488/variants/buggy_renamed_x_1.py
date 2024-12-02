def search(renamed_x, seq):
    l = len(seq)
    for i in range(l):
        if renamed_x <= seq[i]:
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
