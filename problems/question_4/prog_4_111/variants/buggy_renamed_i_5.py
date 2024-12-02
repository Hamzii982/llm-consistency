def sort_age(lst):
    new_lst = []
    while lst:
        oldest = lst[0]
        for renamed_i in range(len(lst)):
            if lst[renamed_i][1] > oldest[1]:
                oldest = lst[renamed_i]
        lst.remove(oldest)
        new_lst.append(oldest)
    print(new_lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
