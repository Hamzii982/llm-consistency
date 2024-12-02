def sort_age(renamed_lst):
    new_lst = []
    while renamed_lst:
        oldest = renamed_lst[0]
        for i in range(len(renamed_lst)):
            if renamed_lst[i][1] > oldest[1]:
                oldest = renamed_lst[i]
        renamed_lst.remove(oldest)
        new_lst.append(oldest)
    print(new_lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
