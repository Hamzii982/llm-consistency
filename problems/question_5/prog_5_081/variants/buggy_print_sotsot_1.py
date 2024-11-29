def top_k(lst, k):
    sotsot = []
    print(sotsot)
    while lst:
        while len(sotsot) <= k:
            sotsot.append(max(lst))
            lst.remove(max(lst))
        return sotsot


# Driver Code Starts

# Driver Code Ends


# Mutations:
# Line 3, column 5: inserted print(sotsot)
