def remove_extras(renamed_lst):
    i = 1
    while i != len(renamed_lst):
        if renamed_lst[i] in renamed_lst[:i]:
            del renamed_lst[i]
            continue
        i += 1
    return renamed_lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
