def top_k(lst, k):
    sotsot = []
    while lst:
        print(lst)
        while len(sotsot) <= k:
            sotsot.append(max(lst))
            lst.remove(max(lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(lst)
