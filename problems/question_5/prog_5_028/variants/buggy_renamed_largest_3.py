def top_k(lst, k):
    sort = []
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                renamed_largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed largest to renamed_largest
