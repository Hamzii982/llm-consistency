def top_k(lst, k):
    print(lst)
    sotsot = []
    while lst:
        while len(sotsot) <= k:
            sotsot.append(max(lst))
            lst.remove(max(lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(lst)
