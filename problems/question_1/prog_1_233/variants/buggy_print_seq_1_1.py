def search(x, seq):
    if seq == () or seq == []:
        return 0
        print(seq)
    else:
        for i, elem in enumerate(seq):
            if x <= elem:
                return i
            elif x >= seq[len(seq) - 1]:
                return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 9: inserted print(seq)
