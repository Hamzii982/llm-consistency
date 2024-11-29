def top_k(lst, k):
    sotsot = []
    while lst:
        while len(sotsot) <= k:
            print(sotsot)
            sotsot.append(max(lst))
            lst.remove(max(lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(sotsot)
