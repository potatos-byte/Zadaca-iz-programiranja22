#Koristeći listu imena iz prethodnog zadatka svakom studentu generirati
#nasumičnu ocjenu od 1 do 5.
#Prebrojati u rječnik koliko ima kojih ocjena.
#Izračunati postotak prolaznosti. (sve ocjene veće od 1)
from random import randint
imena = [
    "Ana", "Marko", "Ivan", "Petra", "Luka", "Marija", "Nikola", "Sara",
    "Matej", "Ema", "Filip", "Mia", "Karlo", "Lea", "Josip", "Iva",
    "Antonio", "Lucija", "David", "Nika", "Tin", "Katarina", "Dominik", "Tea",
    "Matija", "Helena", "Fran", "Paula", "Petar", "Dora", "Andrej", "Lana",
    "Tomislav", "Gabrijela", "Bruno", "Matea", "Stjepan", "Lorena", "Kristijan", "Valentina",
    "Lovro", "Anja", "Borna", "Tena", "Vito", "Martina", "Noa", "Ivana",
    "Jakov", "Magdalena", "Roko", "Monika", "Dino", "Nikolina", "Leon", "Karla",
    "Patrik", "Vanja", "Damjan", "Melani"]
dict = {}
ocjene = {}
for ime in imena:
    dict[ime] = randint(1,5)
for k,v in dict.items():   
    ocjene[v] = ocjene.get(v,0) + 1
print(dict)
print(ocjene)
neg = 0
poz = 0
for k,v in ocjene.items():
    if k != 1:
        poz += v
    else:
        neg += v
ukupno = poz + neg
print(poz)
print(neg)
print("postotak je",(poz/ukupno) * 100)
