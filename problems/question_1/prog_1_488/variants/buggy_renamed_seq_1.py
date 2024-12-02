def search(x, renamed_seq):
    l = len(renamed_seq)
    for i in range(l):
        if x <= renamed_seq[i]:
            break
    return i


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
