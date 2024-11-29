def remove_extras(lst):
    lst1 = []
    for item in lst:
        if item in lst1:
            print(item)
            continue
        else:
            lst1 += item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(item)
