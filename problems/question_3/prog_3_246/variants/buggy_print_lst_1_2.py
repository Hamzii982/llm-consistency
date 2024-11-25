def remove_extras(lst):
    i = 1
    while i != len(lst):
        if lst[i] in lst[:i]:
            del lst[i]
            continue
        i += 1
        print(lst)
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(lst)
