def remove_extras(lst):
    seq = (lst[0],)
    for renamed_i in lst:
        if renamed_i not in seq:
            seq = seq + (renamed_i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
