def sort_age(lst):
    print(lst)
    sort = []
    while lst:
        biggest = 0
        for i in lst:
            if i[1] > biggest:
                biggest = i[1]
        lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
