def remove_extras(lst):
    lst1 = []
    for item in lst:
        if item in lst1:
            continue
        else:
            renamed_lst1 += item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst1 to renamed_lst1
