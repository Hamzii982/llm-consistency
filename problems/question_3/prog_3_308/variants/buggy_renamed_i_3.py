def remove_extras(lst):
    t = []
    for renamed_i in lst:
        if renamed_i not in t:
            t.append(renamed_i)
        else:
            return t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
