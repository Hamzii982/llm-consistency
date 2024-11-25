def remove_extras(lst):
    lst1 = []
    print(lst1)
    for item in lst:
        if item in lst1:
            continue
        else:
            lst1 += item
    return lst1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(lst1)
