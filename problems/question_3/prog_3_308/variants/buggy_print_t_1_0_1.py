def remove_extras(lst):
    t = []
    for i in lst:
        if i not in t:
            t.append(i)
            print(t)
        else:
            return t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(t)
