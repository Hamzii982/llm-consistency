def sort_age(lst):
    sort = []
    while lst:
        biggest = 0
        for renamed_i in lst:
            if renamed_i[1] > biggest:
                biggest = renamed_i[1]
        lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
