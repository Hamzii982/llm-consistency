def sort_age(lst):
    sort = []
    while lst:
        renamed_biggest = 0
        for i in lst:
            if i[1] > renamed_biggest:
                renamed_biggest = i[1]
        lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed biggest to renamed_biggest
