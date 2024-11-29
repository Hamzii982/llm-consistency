def top_k(lst, k):
    counter = 0
    new_lst = []
    while counter < k:
        print(new_lst)
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(new_lst)
