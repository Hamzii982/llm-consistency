def top_k(lst, k):
    renamed_sort = []
    while lst:
        largest = lst[0]
        for i in lst:
            if i > largest:
                largest = i
        renamed_sort.append(i)
    return renamed_sort[: k - 1]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed sort to renamed_sort
