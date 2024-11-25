def search(x, seq):
    print(seq)
    position = 0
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
# Line 2, column 5: inserted print(seq)
