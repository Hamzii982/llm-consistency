def sort_age(lst):
    sort = []
    while lst:
        biggest = lst[0]
        for i in lst:
            print(biggest)
            if i[1] > biggest[1]:
                biggest - i
        lst.remove(biggest)
        sort.append(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(biggest)
