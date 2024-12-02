def top_k(lst, k):
    counter = 0
    new_lst = []
    while counter < k:
        renamed_maxi = max(lst)
        new_lst.append(renamed_maxi)
        lst.remove(renamed_maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Renamed maxi to renamed_maxi
