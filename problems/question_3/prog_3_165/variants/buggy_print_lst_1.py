def remove_extras(lst):
    i = 0
    print(lst)
    while i < len(lst):
        if lst[0] in lst[1:]:
            lst.remove(lst[0])
        i = i + 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(lst)
