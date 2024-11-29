def search(x, seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    for i in range(len(seq)):
        if seq[i] >= x:
            print(seq)
            return i
        else:
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(seq)
