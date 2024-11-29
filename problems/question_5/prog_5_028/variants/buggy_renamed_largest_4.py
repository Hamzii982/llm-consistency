def top_k(lst, k):
    sort = []
    while lst:
        renamed_largest = lst[0]
        for i in lst:
            if i > renamed_largest:
                renamed_largest = i
        sort.append(i)
    return sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed largest to renamed_largest
