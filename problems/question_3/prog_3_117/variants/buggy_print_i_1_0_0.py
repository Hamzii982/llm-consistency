def remove_extras(lst):
    newlist = []
    for i in lst:
        if i in newlist:
            print(i)
            continue
        else:
            newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(i)
