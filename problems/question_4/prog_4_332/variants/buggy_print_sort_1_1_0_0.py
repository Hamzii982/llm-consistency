def sort_age(lst):
    sort = []
    while lst:
        biggest = lst[0]
        for i in lst:
            if i[1] > biggest[1]:
                print(sort)
                biggest - i
        lst.remove(biggest)
        sort.append(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 17: inserted print(sort)
