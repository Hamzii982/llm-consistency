def remove_extras(renamed_lst):
    t = []
    for i in renamed_lst:
        if i not in t:
            t.append(i)
        else:
            return t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
