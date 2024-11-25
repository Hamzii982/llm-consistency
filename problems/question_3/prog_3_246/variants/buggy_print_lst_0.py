def remove_extras(lst):
    print(lst)
    i = 1
    while i != len(lst):
        if lst[i] in lst[:i]:
            del lst[i]
            continue
        i += 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
