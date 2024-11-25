def remove_extras(lst):
    seq = (lst[0],)
    for i in lst:
        if i not in seq:
            print(lst)
            seq = seq + (i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(lst)
