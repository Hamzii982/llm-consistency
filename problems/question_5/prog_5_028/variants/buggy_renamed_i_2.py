def top_k(lst, k):
    sort = []
    while lst:
        largest = lst[0]
        for renamed_i in lst:
            if renamed_i > largest:
                largest = renamed_i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
