def remove_extras(renamed_lst):
    seq = (renamed_lst[0],)
    for i in renamed_lst:
        if i not in seq:
            seq = seq + (i,)
    return seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
