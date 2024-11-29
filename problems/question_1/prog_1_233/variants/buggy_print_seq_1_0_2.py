def search(x, seq):
    if seq == () or seq == []:
        return 0
    else:
        for i, elem in enumerate(seq):
            if x <= elem:
                return i
            elif x >= seq[len(seq) - 1]:
                return len(seq)
            print(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 13: inserted print(seq)
