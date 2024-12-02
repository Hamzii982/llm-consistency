def search(x, seq):
    renamed_l = len(seq)
    for i in range(renamed_l):
        if x <= seq[i]:
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed l to renamed_l
