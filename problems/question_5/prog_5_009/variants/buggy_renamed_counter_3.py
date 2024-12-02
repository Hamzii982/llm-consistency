def top_k(lst, k):
    n = len(lst) - k
    renamed_counter = 0
    while renamed_counter < k:
        lst.remove(min(lst))
        renamed_counter = renamed_counter + 1
    sort_list = []
    while lst != []:
        sort_lst.append(max(lst))
        lst.remove(max(lst))
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed counter to renamed_counter
