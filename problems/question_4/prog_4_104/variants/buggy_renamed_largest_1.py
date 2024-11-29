def sort_age(lst):
    sort1 = []
    while lst:
        renamed_largest = lst[0][1]
        if i[1] > renamed_largest:
            renamed_largest = i[1]
        lst.remove(i)
        sort1.append(i)
    return sort1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed largest to renamed_largest
