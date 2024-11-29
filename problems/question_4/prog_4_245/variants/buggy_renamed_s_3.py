def sort_age(lst):
    list1 = []
    smallest = lst[0][1]
    renamed_s = (lst[0],)
    for i in range(1, len(lst)):
        if lst[i][1] < smallest:
            smallest = lst[i][1]
            renamed_s = (lst[i],)
        list1 += renamed_s
    return list1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed s to renamed_s
