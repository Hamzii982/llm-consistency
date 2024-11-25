def remove_extras(lst):
    seq = (lst[0],)
    print(lst)
    for i in lst:
        if i not in seq:
            seq = seq + (i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(lst)
