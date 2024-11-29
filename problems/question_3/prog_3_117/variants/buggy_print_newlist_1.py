def remove_extras(lst):
    newlist = []
    print(newlist)
    for i in lst:
        if i in newlist:
            continue
        else:
            newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(newlist)
