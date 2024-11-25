def remove_extras(lst):
    t = []
    for i in lst:
        if i not in t:
            t.append(i)
        else:
            return t
        print(lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(lst)
