def search(x, seq):
    """Takes in a value x and a sorted sequence seq, and returns the
    position that x should go to such that the sequence remains sorted"""
    renamed_counter = 0
    if len(seq) == 0:
        return 0
    for i in seq:
        if x < i:
            return renamed_counter
        else:
            renamed_counter += 1
    return renamed_counter


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed counter to renamed_counter
