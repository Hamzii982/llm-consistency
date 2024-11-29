def top_k(renamed_lst, k):
    for i in range(len(renamed_lst)):
        for j in range(len(renamed_lst) - 1):
            if renamed_lst[j] > renamed_lst[j + 1]:
                renamed_lst[j] = renamed_lst[j + 1]
                renamed_lst[j + 1] = renamed_lst[j]
    renamed_lst.reverse()
    return renamed_lst[:k]
    pass


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
