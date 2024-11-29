def sort_age(lst):
    list1 = []
    smallest = lst[0][1]
    s = (lst[0],)
    for i in range(1, len(lst)):
        if lst[i][1] < smallest:
            print(smallest)
            smallest = lst[i][1]
            s = (lst[i],)
        list1 += s
    return list1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 13: inserted print(smallest)
