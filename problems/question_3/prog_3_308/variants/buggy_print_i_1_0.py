def remove_extras(lst):
    t = []
    for i in lst:
        print(i)
        if i not in t:
            t.append(i)
        else:
            return t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(i)
