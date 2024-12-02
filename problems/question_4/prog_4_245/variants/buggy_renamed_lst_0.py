def sort_age(renamed_lst):
    list1 = []
    smallest = renamed_lst[0][1]
    s = (renamed_lst[0],)
    for i in range(1, len(renamed_lst)):
        if renamed_lst[i][1] < smallest:
            smallest = renamed_lst[i][1]
            s = (renamed_lst[i],)
        list1 += s
    return list1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
