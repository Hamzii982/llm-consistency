def search(x, seq):
    print(seq)
    if seq == () or seq == []:
        return 0
    else:
        for i, elem in enumerate(seq):
            if x <= elem:
                return i
            elif x >= seq[len(seq) - 1]:
                return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(seq)
