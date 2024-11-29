def top_k(lst, k):
    i = 0
    while i + 1 < len(lst):
        if lst[i] < lst[i + 1]:
            lst.extend([i])
            lst.pop(i)
            i = 0
        else:
            renamed_i += 1
    return lst[:k]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
