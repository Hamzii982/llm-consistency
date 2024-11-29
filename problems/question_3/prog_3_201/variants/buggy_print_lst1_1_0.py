def remove_extras(lst):
    lst1 = []
    for item in lst:
        print(lst1)
        if item in lst1:
            continue
        else:
            lst1 += item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(lst1)
