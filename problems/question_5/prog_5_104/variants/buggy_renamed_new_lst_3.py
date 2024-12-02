def top_k(lst, k):
    counter = 0
    renamed_new_lst = []
    while counter < k:
        maxi = max(lst)
        renamed_new_lst.append(maxi)
        lst.remove(maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed new_lst to renamed_new_lst
