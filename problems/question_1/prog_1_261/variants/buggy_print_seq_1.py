def search(x, seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    print(seq)
    for i in range(len(seq)):
        if seq[i] >= x:
            return i
        else:
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 5: inserted print(seq)
