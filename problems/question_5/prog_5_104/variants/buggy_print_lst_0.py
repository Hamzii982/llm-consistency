def top_k(lst, k):
    print(lst)
    counter = 0
    new_lst = []
    while counter < k:
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
