def top_k(lst, k):
    counter = 0
    print(counter)
    new_lst = []
    while counter < k:
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        counter += 1


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(counter)
