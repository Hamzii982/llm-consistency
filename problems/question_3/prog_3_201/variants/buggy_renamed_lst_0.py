def remove_extras(renamed_lst):
    lst1 = []
    for item in renamed_lst:
        if item in lst1:
            continue
        else:
            lst1 += item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
