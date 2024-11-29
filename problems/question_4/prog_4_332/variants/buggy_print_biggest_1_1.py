def sort_age(lst):
    sort = []
    while lst:
        biggest = lst[0]
        print(biggest)
        for i in lst:
            if i[1] > biggest[1]:
                biggest - i
        lst.remove(biggest)
        sort.append(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(biggest)
