import math
def distance(a, b):
    dist=0
    for i in range(len(a)):
        dist+= abs(b[i]-a[i])
    
    return dist
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
def distance(a, b):
    dist=0
    for i in range(len(a)):
        dist+= (b[i]-a[i])**2

    return math.sqrt(dist)
    
