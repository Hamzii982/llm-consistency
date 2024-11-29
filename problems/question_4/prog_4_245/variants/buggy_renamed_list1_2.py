def sort_age(lst):
    renamed_list1 = []
    smallest = lst[0][1]
    s = (lst[0],)
    for i in range(1, len(lst)):
        if lst[i][1] < smallest:
            smallest = lst[i][1]
            s = (lst[i],)
        renamed_list1 += s
    return renamed_list1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed list1 to renamed_list1
