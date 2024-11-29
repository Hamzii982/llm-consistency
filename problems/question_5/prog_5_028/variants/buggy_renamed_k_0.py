def top_k(lst, renamed_k):
    sort = []
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
        sort.append(i)
    return sort[: renamed_k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
