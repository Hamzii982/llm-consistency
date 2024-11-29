def top_k(lst, k):
    i = 0
    while i + 1 < len(lst):
        if lst[i] < lst[i + 1]:
            lst.extend([i])
            lst.pop(i)
            renamed_i = 0
        else:
            i += 1
    return lst[:k]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
