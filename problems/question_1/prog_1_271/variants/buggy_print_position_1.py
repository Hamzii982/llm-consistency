def search(x, seq):
    position = 0
    print(position)
    while position < len(seq) - 1:
        if seq[position] == x:
            break
        elif seq[position] > x:
            break
        position = position + 1
    if seq[position] < x:
        position = position + 1
    return position


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(position)
