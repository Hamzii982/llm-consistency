def top_k(lst, k):
    counter = 0
    new_lst = []
    while counter < k:
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        print(new_lst)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(new_lst)
