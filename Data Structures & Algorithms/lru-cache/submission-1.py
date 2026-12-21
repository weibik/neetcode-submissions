class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}


    def get(self, key: int) -> int:
        val = self.cache.get(key, -1)
        if val != -1:
            del self.cache[key]
            self.cache[key] = val
        return val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            del self.cache[key]
        self.cache[key] = value
        if len(self.cache) > self.cap:
            del self.cache[next(iter(self.cache.keys()))]        

# Solution:
# On the internet the most common solution is to use dobule linked list, but here I found another solution
# Essentially python keeps the items in dict with the order of insert, so right element is most recent and left is the oldest one
# In that solution if we get an element, then we remove it and add it, so it goes at the end of the dict
# During the put we also do the same (but remove the element only if it's already there) and then if we have too many elements we delete the first element from the fict (next(iter(dict.keys)))