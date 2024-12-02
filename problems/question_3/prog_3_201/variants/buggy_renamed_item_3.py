def remove_extras(lst):
    lst1 = []
    for renamed_item in lst:
        if renamed_item in lst1:
            continue
        else:
            lst1 += renamed_item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed item to renamed_item
