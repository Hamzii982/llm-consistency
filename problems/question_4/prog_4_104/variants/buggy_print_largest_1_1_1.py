def sort_age(lst):
    sort1 = []
    while lst:
        largest = lst[0][1]
        if i[1] > largest:
            largest = i[1]
            print(largest)
        lst.remove(i)
        sort1.append(i)
    return sort1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 13: inserted print(largest)
