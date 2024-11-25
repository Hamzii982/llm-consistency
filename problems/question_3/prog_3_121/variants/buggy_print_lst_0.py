def remove_extras(lst):
    print(lst)
    seq = (lst[0],)
    for i in lst:
        if i not in seq:
            seq = seq + (i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
