def remove_extras(lst):
    lst1 = []
    for item in lst:
        if item in lst1:
            continue
            print(item)
        else:
            lst1 += item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 13: inserted print(item)
