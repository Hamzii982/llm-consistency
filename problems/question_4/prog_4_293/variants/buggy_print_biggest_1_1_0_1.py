def sort_age(lst):
    sort = []
    while lst:
        biggest = 0
        for i in lst:
            if i[1] > biggest:
                biggest = i[1]
                print(biggest)
        lst.remove(i)
        sort.append(i)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 17: inserted print(biggest)
