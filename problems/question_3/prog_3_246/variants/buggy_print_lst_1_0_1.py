def remove_extras(lst):
    i = 1
    while i != len(lst):
        if lst[i] in lst[:i]:
            del lst[i]
            print(lst)
            continue
        i += 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(lst)
