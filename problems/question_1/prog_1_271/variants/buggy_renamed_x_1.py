def search(renamed_x, seq):
    position = 0
    while position < len(seq) - 1:
        if seq[position] == renamed_x:
            break
        elif seq[position] > renamed_x:
            break
        position = position + 1
    if seq[position] < renamed_x:
        position = position + 1
    return position


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
