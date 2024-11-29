def top_k(lst, k):
    renamed_counter = 0
    new_lst = []
    while renamed_counter < k:
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        renamed_counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed counter to renamed_counter
