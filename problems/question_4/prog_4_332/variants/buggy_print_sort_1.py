def sort_age(lst):
    sort = []
    print(sort)
    while lst:
        biggest = lst[0]
        for i in lst:
            if i[1] > biggest[1]:
                biggest - i
        lst.remove(biggest)
        sort.append(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(sort)
