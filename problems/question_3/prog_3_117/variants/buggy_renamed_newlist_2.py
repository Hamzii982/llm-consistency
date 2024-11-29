def remove_extras(lst):
    renamed_newlist = []
    for i in lst:
        if i in renamed_newlist:
            continue
        else:
            renamed_newlist += i
    return renamed_newlist


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed newlist to renamed_newlist
