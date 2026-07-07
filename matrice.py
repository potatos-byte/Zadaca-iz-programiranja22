"""napisi program koji generira kvadratnu matricu 7x7.
elemnt su nasumicni brojevo od 1 do 9.
zatim napistati program koji racuna zbroj elemnata na rubovima matrice."""
from random import randint
r = 7
s = 7
matrica = [] 
for i in range(r):
    red = []
    for j in range(s):
        red.append(randint(1,9))
    matrica.append(red)
for red in matrica:
    print(red)
for i in range(r):
    for j in range(s):
        print(matrica[i][j])
suma = 0
for i in range(r):
    for j in range(s):
        if (i == 0 or i == r - 1 or j == 0 or j == s - 1):
            s = s + matrica[i][j]
            
print(s)
