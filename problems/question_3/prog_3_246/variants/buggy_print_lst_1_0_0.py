def remove_extras(lst):
    i = 1
    while i != len(lst):
        if lst[i] in lst[:i]:
            print(lst)
            del lst[i]
            continue
        i += 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(lst)
