def search(x, seq):
    renamed_position = 0
    while renamed_position < len(seq) - 1:
        if seq[renamed_position] == x:
            break
        elif seq[renamed_position] > x:
            break
        renamed_position = renamed_position + 1
    if seq[renamed_position] < x:
        renamed_position = renamed_position + 1
    return renamed_position


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed position to renamed_position
