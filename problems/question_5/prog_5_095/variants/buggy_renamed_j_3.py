def top_k(lst, k):
    for i in range(len(lst)):
        for renamed_j in range(len(lst) - 1):
            if lst[renamed_j] > lst[renamed_j + 1]:
                lst[renamed_j] = lst[renamed_j + 1]
                lst[renamed_j + 1] = lst[renamed_j]
    lst.reverse()
    return lst[:k]
    pass


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed j to renamed_j
