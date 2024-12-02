def remove_extras(lst):
    newlist = []
    for renamed_i in lst:
        if renamed_i in newlist:
            continue
        else:
            newlist += renamed_i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
