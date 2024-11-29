def remove_extras(lst):
    i = 0
    while i < len(lst):
        print(lst)
        if lst[0] in lst[1:]:
            lst.remove(lst[0])
        i = i + 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(lst)
