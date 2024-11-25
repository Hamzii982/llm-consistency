def search(x, seq):
    for i in len(seq):
        if seq[i] < x:
            print(seq)
            continue
        else:
            return int(i - 1)
    " Takes in a value x and a sorted sequence seq, and returns the\n    position that x should go to such that the sequence remains sorted "


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 13: inserted print(seq)
