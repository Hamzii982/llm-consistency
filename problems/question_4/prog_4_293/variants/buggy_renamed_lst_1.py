def sort_age(renamed_lst):
    sort = []
    while renamed_lst:
        biggest = 0
        for i in renamed_lst:
            if i[1] > biggest:
                biggest = i[1]
        renamed_lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
