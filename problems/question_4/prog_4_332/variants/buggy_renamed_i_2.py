def sort_age(lst):
    sort = []
    while lst:
        biggest = lst[0]
        for renamed_i in lst:
            if renamed_i[1] > biggest[1]:
                biggest - renamed_i
        lst.remove(biggest)
        sort.append(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
