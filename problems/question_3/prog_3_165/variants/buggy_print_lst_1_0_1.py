def remove_extras(lst):
    i = 0
    while i < len(lst):
        if lst[0] in lst[1:]:
            lst.remove(lst[0])
            print(lst)
        i = i + 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(lst)
