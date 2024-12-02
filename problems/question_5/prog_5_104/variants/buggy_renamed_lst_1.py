def top_k(renamed_lst, k):
    counter = 0
    new_lst = []
    while counter < k:
        maxi = max(renamed_lst)
        new_lst.append(maxi)
        renamed_lst.remove(maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed lst to renamed_lst
