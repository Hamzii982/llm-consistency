def search(x, seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    for renamed_i in range(len(seq)):
        if seq[renamed_i] >= x:
            return renamed_i
        else:
            return len(seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
