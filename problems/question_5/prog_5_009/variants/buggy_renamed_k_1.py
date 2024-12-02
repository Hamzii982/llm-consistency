def top_k(lst, renamed_k):
    n = len(lst) - renamed_k
    counter = 0
    while counter < renamed_k:
        lst.remove(min(lst))
        counter = counter + 1
    sort_list = []
    while lst != []:
        sort_lst.append(max(lst))
        lst.remove(max(lst))
    return sort_list


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
