def sort_age(lst):
    sort1 = []
    while lst:
        largest = lst[0][1]
        if i[1] > largest:
            largest = i[1]
        lst.remove(i)
        sort1.append(i)
        print(largest)
    return sort1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 9, column 9: inserted print(largest)
