def top_k(lst, k):
    counter = 0
    new_lst = []
    while counter < k:
        maxi = max(lst)
        new_lst.append(maxi)
        lst.remove(maxi)
        counter += 1
        print(counter)


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 9, column 9: inserted print(counter)
