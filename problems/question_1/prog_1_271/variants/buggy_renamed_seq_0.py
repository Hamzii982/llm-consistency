def search(x, renamed_seq):
    position = 0
    while position < len(renamed_seq) - 1:
        if renamed_seq[position] == x:
            break
        elif renamed_seq[position] > x:
            break
        position = position + 1
    if renamed_seq[position] < x:
        position = position + 1
    return position


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
