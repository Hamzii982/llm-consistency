def sort_age(lst):
    new_lst = []
    while lst:
        oldest = lst[0]
        for i in range(len(lst)):
            if lst[i][1] > oldest[1]:
                renamed_oldest = lst[i]
        lst.remove(oldest)
        new_lst.append(oldest)
    print(new_lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed oldest to renamed_oldest
