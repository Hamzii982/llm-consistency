def search(x, renamed_seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    for i in range(len(renamed_seq)):
        if renamed_seq[i] >= x:
            return i
        else:
            return len(renamed_seq)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
