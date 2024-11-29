def remove_extras(lst):
    renamed_seq = (lst[0],)
    for i in lst:
        if i not in renamed_seq:
            renamed_seq = renamed_seq + (i,)
    return renamed_seq


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed seq to renamed_seq
