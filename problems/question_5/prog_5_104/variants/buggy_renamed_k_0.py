def top_k(lst, renamed_k):
    counter = 0
    new_lst = []
    while counter < renamed_k:
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed k to renamed_k
