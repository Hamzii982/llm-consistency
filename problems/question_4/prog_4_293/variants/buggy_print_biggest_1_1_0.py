def sort_age(lst):
    sort = []
    while lst:
        biggest = 0
        for i in lst:
            print(biggest)
            if i[1] > biggest:
                biggest = i[1]
        lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(biggest)
