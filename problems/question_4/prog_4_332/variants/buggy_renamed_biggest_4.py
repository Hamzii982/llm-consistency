def sort_age(lst):
    sort = []
    while lst:
        renamed_biggest = lst[0]
        for i in lst:
            if i[1] > renamed_biggest[1]:
                renamed_biggest - i
        lst.remove(renamed_biggest)
        sort.append(renamed_biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed biggest to renamed_biggest
