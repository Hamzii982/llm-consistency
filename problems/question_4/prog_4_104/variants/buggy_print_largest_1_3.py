def sort_age(lst):
    sort1 = []
    while lst:
        largest = lst[0][1]
        if i[1] > largest:
            largest = i[1]
        lst.remove(i)
        print(largest)
        sort1.append(i)
    return sort1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(largest)
