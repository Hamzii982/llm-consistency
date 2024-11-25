def remove_extras(lst):
    seq = (lst[0],)
    for i in lst:
        print(seq)
        if i not in seq:
            seq = seq + (i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(seq)
