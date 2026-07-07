#Napisati rekurzivnu funkciju koja kao parametar prima string,
#a kao rezultat taj string ispisuje sa zada.

def obrnuti(s):
    if s=="":
        return ""
    else:
        return s[-1] + obrni(s[:-1])

tekst = input()
print(obrnuti(tekst))
