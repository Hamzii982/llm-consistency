def remove_extras(lst):
    newlist = []
    for i in lst:
        if i in newlist:
            continue
        else:
            print(newlist)
            newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 13: inserted print(newlist)
