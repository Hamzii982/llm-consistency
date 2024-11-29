def search(x, seq):
    if seq == []:
        return 0
    else:
        print(seq)
        for i, elem in enumerate(seq):
            if x < elem:
                return i
            elif x == elem:
                return i
            elif i == len(seq) - 1:
                return i + 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(seq)
