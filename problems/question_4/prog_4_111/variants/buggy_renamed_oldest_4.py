def sort_age(lst):
    new_lst = []
    while lst:
        renamed_oldest = lst[0]
        for i in range(len(lst)):
            if lst[i][1] > renamed_oldest[1]:
                renamed_oldest = lst[i]
        lst.remove(renamed_oldest)
        new_lst.append(renamed_oldest)
    print(new_lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed oldest to renamed_oldest
