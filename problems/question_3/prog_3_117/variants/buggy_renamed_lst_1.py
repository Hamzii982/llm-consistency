def remove_extras(renamed_lst):
    newlist = []
    for i in renamed_lst:
        if i in newlist:
            continue
        else:
            newlist += i
    return newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
