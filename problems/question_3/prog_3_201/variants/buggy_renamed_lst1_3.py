def remove_extras(lst):
    renamed_lst1 = []
    for item in lst:
        if item in renamed_lst1:
            continue
        else:
            renamed_lst1 += item
    return renamed_lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst1 to renamed_lst1
