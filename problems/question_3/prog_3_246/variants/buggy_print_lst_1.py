def remove_extras(lst):
    i = 1
    print(lst)
    while i != len(lst):
        if lst[i] in lst[:i]:
            del lst[i]
            continue
        i += 1
    return lst


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(lst)
