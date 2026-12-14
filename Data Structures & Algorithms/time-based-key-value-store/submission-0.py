class TimeMap:

    def __init__(self):
        self.hash_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hash_map[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        val = self.hash_map[key]
        l, r = 0, len(val) - 1
        res = ""

        while l <= r:
            m = (l + r) // 2
            if val[m][1] <= timestamp:
                res = val[m][0]
                l = m + 1
            else:
                r = m - 1
        return res
        
            


# Solution
# Mamy hashmape z kluczem i listą tuple w srodku, np.
# {
#    "alice": [("happy", 1), ("sad", 3)],
#    "bob":   [("ok", 2)],
# }
# Naszym celem jest znalezienie takiej wartosci, ktora jest jak najblizej podanego w get timestamp
# Zeby to zrobic to w funkcji get wybieramy od razu dany klucz z hash mapy i wtedyrobimy binary search na indeksie 1 każdej tuple - gdy znajdujemy wynik pasujący do przypisujemy do niego res i probujemy dalej (moze uda sie znalezc wiekszy). Na koncu zwracamy res.
