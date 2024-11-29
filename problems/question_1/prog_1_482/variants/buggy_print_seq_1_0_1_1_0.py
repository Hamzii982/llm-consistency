def search(x, seq):
    if seq == []:
        return 0
    else:
        for i, elem in enumerate(seq):
            if x < elem:
                return i
            elif x == elem:
                return i
            else:
                print(seq)
                if i == len(seq) - 1:
                    return i + 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 13: inserted print(seq)
