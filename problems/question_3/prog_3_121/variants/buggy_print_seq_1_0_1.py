def remove_extras(lst):
    seq = (lst[0],)
    for i in lst:
        if i not in seq:
            seq = seq + (i,)
            print(seq)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(seq)
