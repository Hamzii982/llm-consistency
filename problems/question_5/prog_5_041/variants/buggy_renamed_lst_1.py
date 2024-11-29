def top_k(renamed_lst, k):
    i = 0
    while i + 1 < len(renamed_lst):
        if renamed_lst[i] < renamed_lst[i + 1]:
            renamed_lst.extend([i])
            renamed_lst.pop(i)
            i = 0
        else:
            i += 1
    return renamed_lst[:k]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
