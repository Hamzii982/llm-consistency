def search(x, seq):
    position = 0
    while position < len(seq) - 1:
        if seq[position] == x:
            break
            print(position)
        elif seq[position] > x:
            break
        position = position + 1
    if seq[position] < x:
        position = position + 1
    return position


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 13: inserted print(position)
