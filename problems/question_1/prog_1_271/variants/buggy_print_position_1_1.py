def search(x, seq):
    position = 0
    while position < len(seq) - 1:
        if seq[position] == x:
            break
        elif seq[position] > x:
            break
        print(position)
        position = position + 1
    if seq[position] < x:
        position = position + 1
    return position


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(position)
