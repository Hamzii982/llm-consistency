def remove_extras(lst):
    print(lst)
    newlist = []
    for i in lst:
        if i in newlist:
            continue
        else:
            newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
