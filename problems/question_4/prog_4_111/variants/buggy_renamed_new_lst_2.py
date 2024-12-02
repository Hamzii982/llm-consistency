def sort_age(lst):
    renamed_new_lst = []
    while lst:
        oldest = lst[0]
        for i in range(len(lst)):
            if lst[i][1] > oldest[1]:
                oldest = lst[i]
        lst.remove(oldest)
        renamed_new_lst.append(oldest)
    print(renamed_new_lst)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed new_lst to renamed_new_lst
