def search(x, seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    for i in range(len(seq)):
        if seq[i] >= x:
            return i
        else:
            return len(seq)
    print(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 9, column 5: inserted print(seq)
