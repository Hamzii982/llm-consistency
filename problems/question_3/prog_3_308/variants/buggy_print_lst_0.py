def remove_extras(lst):
    print(lst)
    t = []
    for i in lst:
        if i not in t:
            t.append(i)
        else:
            return t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
