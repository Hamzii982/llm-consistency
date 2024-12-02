def top_k(lst, renamed_k):
    for i in range(len(lst)):
        for j in range(len(lst) - 1):
            if lst[j] > lst[j + 1]:
                lst[j] = lst[j + 1]
                lst[j + 1] = lst[j]
    lst.reverse()
    return lst[:renamed_k]
    pass


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
