def remove_extras(lst):
    newlist = []
    for i in lst:
        if i in newlist:
            continue
        else:
            newlist += i
        print(newlist)
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(newlist)
