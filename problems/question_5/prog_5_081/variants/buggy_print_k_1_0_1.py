def top_k(lst, k):
    sotsot = []
    while lst:
        while len(sotsot) <= k:
            sotsot.append(max(lst))
            print(k)
            lst.remove(max(lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 6, column 13: inserted print(k)
