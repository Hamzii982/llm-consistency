def top_k(renamed_lst, k):
    sort = []
    while renamed_lst:
        largest = renamed_lst[0]
        for i in renamed_lst:
            if i > largest:
                largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
