def search(renamed_x, seq):
    for i in len(seq):
        if seq[i] < renamed_x:
            continue
        else:
            return int(i - 1)
    " Takes in a value x and a sorted sequence seq, and returns the\n    position that x should go to such that the sequence remains sorted "


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed x to renamed_x
