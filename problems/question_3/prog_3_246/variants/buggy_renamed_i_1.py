def remove_extras(lst):
    i = 1
    while i != len(lst):
        if lst[i] in lst[:i]:
            del lst[i]
            continue
        renamed_i += 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
