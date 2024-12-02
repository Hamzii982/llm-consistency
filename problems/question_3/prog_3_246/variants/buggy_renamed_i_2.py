def remove_extras(lst):
    renamed_i = 1
    while renamed_i != len(lst):
        if lst[renamed_i] in lst[:renamed_i]:
            del lst[renamed_i]
            continue
        renamed_i += 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
