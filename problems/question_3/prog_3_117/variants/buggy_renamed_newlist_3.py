def remove_extras(lst):
    newlist = []
    for i in lst:
        if i in newlist:
            continue
        else:
            renamed_newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed newlist to renamed_newlist
