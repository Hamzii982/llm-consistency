def sort_age(lst):
    list1 = []
    smallest = lst[0][1]
    s = (lst[0],)
    for renamed_i in range(1, len(lst)):
        if lst[renamed_i][1] < smallest:
            smallest = lst[renamed_i][1]
            s = (lst[renamed_i],)
        list1 += s
    return list1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
