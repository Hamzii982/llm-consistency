def remove_extras(lst):
    t = []
    for i in lst:
        if i not in t:
            print(lst)
            t.append(i)
        else:
            return t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(lst)
