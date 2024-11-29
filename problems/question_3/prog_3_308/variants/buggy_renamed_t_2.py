def remove_extras(lst):
    renamed_t = []
    for i in lst:
        if i not in renamed_t:
            renamed_t.append(i)
        else:
            return renamed_t


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed t to renamed_t
