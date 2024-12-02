def remove_extras(renamed_lst):
    i = 0
    while i < len(renamed_lst):
        if renamed_lst[0] in renamed_lst[1:]:
            renamed_lst.remove(renamed_lst[0])
        i = i + 1
    return renamed_lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
