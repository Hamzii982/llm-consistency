def top_k(renamed_lst, k):
    n = len(renamed_lst) - k
    counter = 0
    while counter < k:
        renamed_lst.remove(min(renamed_lst))
        counter = counter + 1
    sort_list = []
    while renamed_lst != []:
        sort_lst.append(max(renamed_lst))
        renamed_lst.remove(max(renamed_lst))
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
