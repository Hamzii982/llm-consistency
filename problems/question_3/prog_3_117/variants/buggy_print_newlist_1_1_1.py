def remove_extras(lst):
    newlist = []
    for i in lst:
        if i in newlist:
            continue
            print(newlist)
        else:
            newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 13: inserted print(newlist)
