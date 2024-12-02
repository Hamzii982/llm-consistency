def remove_extras(lst):
    renamed_i = 0
    while renamed_i < len(lst):
        if lst[0] in lst[1:]:
            lst.remove(lst[0])
        renamed_i = renamed_i + 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
