def remove_extras(lst):
    i = 0
    while i < len(lst):
        if lst[0] in lst[1:]:
            print(lst)
            lst.remove(lst[0])
        i = i + 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(lst)
