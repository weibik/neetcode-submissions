import copy

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_k = float("infinity")


        while l <= r:
            curr_k = (l + r) // 2
            hours = 0
            for p in piles:
                hours += math.ceil(p / curr_k)
            if hours <= h:
                min_k = min(min_k, curr_k)
                r = curr_k - 1
            else: 
                l = curr_k + 1


            # copy_of_piles = copy.deepcopy(piles)

            # i = 0
            # steps = 0
            # while i <= len(piles):
            #     print("i " + str(i))
            #     print("steps " + str(steps) )
            #     print("copy_of_piles:  " + str(piles) )
            #     if steps >= h:
            #         print("step >= h if")
            #         break
            #     if copy_of_piles[i] <= curr_k:
            #         print("copy_of_piles[i] <= curr_k if")
            #         copy_of_piles[i] = 0
            #         steps += 1
            #         i += 1
            #     elif copy_of_piles[i] > curr_k:
            #         print("copy_of_piles[i] > curr_k if")
            #         steps += 1
            #         copy_of_piles[i] -= curr_k
            # min_k = min(min_k, curr_k)
            
        
        return min_k
                


# zadaniem jest znalezienie najlepszej liczby godzin na ruch, ktora spelni zjedzenie wszystkich bananow ponizej h godzin
# zaczynam od ustawienia krancow l, r na 0 oraz maks liczby h(bo wiecej na pewno nie bedzie dobra odpowiedzia)
# ustawiam potencjalna odpowiedz jako srodek zakresu
# Teraz trzeba sparwdzic czy dana liczba k spelnia nasz warunek - to jest na ten moment dla mnie nie zrozumiale

            
                