def top_k(lst, renamed_k):
    i = 0
    while i + 1 < len(lst):
        if lst[i] < lst[i + 1]:
            lst.extend([i])
            lst.pop(i)
            i = 0
        else:
            i += 1
    return lst[:renamed_k]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
