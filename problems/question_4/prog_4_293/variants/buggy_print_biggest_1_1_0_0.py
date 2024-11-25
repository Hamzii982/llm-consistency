def sort_age(lst):
    sort = []
    while lst:
        biggest = 0
        for i in lst:
            if i[1] > biggest:
                print(biggest)
                biggest = i[1]
        lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 17: inserted print(biggest)
