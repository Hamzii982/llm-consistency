def remove_extras(lst):
    seq = (lst[0],)
    for i in lst:
        if i not in seq:
            renamed_seq = renamed_seq + (i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
