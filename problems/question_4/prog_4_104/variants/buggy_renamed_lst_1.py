def sort_age(renamed_lst):
    sort1 = []
    while renamed_lst:
        largest = renamed_lst[0][1]
        if i[1] > largest:
            largest = i[1]
        renamed_lst.remove(i)
        sort1.append(i)
    return sort1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
