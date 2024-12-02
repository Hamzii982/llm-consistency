def search(x, seq):
    for renamed_i in len(seq):
        if seq[renamed_i] < x:
            continue
        else:
            return int(renamed_i - 1)
    " Takes in a value x and a sorted sequence seq, and returns the\n    position that x should go to such that the sequence remains sorted "


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
