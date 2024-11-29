def top_k(lst, k):
    renamed_i = 0
    while renamed_i + 1 < len(lst):
        if lst[renamed_i] < lst[renamed_i + 1]:
            lst.extend([renamed_i])
            lst.pop(renamed_i)
            renamed_i = 0
        else:
            renamed_i += 1
    return lst[:k]


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed i to renamed_i
