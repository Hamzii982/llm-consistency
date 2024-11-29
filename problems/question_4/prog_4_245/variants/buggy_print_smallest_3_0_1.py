def sort_age(lst):
    list1 = []
    smallest = lst[0][1]
    s = (lst[0],)
    for i in range(1, len(lst)):
        if lst[i][1] < smallest:
            smallest = lst[i][1]
            print(smallest)
            s = (lst[i],)
        list1 += s
    return list1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 13: inserted print(smallest)
