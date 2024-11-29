def search(renamed_x, seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    for i in range(len(seq)):
        if seq[i] >= renamed_x:
            return i
        else:
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
