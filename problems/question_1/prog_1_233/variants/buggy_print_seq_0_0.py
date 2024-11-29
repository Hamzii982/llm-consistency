def search(x, seq):
    if seq == () or seq == []:
        print(seq)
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
# Line 3, column 9: inserted print(seq)
