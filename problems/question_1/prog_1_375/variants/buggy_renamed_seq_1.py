def search(x, renamed_seq):
    for i in len(renamed_seq):
        if renamed_seq[i] < x:
            continue
        else:
            return int(i - 1)
    " Takes in a value x and a sorted sequence seq, and returns the\n    position that x should go to such that the sequence remains sorted "


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
