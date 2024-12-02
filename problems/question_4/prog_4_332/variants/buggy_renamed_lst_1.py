def sort_age(renamed_lst):
    sort = []
    while renamed_lst:
        biggest = renamed_lst[0]
        for i in renamed_lst:
            if i[1] > biggest[1]:
                biggest - i
        renamed_lst.remove(biggest)
        sort.append(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
