def sort_age(lst):
    sort = []
    while lst:
        biggest = 0
        for i in lst:
            if i[1] > biggest:
                biggest = i[1]
        lst.remove(i)
        sort.append(i)
        print(biggest)
    return sort


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 10, column 9: inserted print(biggest)
