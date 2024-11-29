def top_k(lst, k):
    sotsot = []
    while lst:
        while len(sotsot) <= k:
            sotsot.append(max(lst))
            lst.remove(max(lst))
            print(sotsot)
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 7, column 13: inserted print(sotsot)
