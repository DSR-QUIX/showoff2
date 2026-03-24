import time
import random
import string
import subprocess
class Pass:
    def __init__(self,password):
         self.password = password
class New:
     def __int__(self,malelitery,duzelitery,cyfry,znakispecjalne):
          self.maletery =  malelitery
          self.duzelitery = duzelitery
          self.cyfry = cyfry
          self.znakispecjalne = znakispecjalne

name = input("jak masz na imie: ")
secondname = input("jak masz na drugie imie: ")
print(f"Czesc {name} {secondname} milo cie widziec w naszym skrypcie")

malelitery = 0
duzelitery = 0 
cyfry = 0 
znakispecjalne = 0

password_input = input("Wprowadz haslo: ")

for znak in password_input:
        if znak.isupper():
            malelitery += 1
        elif znak.islower():
             duzelitery += 1
        elif znak.isdigit():
             cyfry += 1
        else:
             znakispecjalne += 1

password = Pass(password_input)


print("Poczekaj moze to chwilke potrwac")
time.sleep(3)
print("na poczatku sprawdzimy twoje haslo a potem pomozemy ci je ulepszyc")
wynik1 = malelitery
wynik2 = duzelitery
wynik3 = cyfry
wynik4 = znakispecjalne
HS_BDMC = "Bardzo mocne haslo"
HS_MC = "Mocne haslo"
HS_SR = "Srednie haslo"
HS_WK = "Slabe haslo"
HS_CR = "Haslo krytyczne"

if len(password_input) >= 14 and malelitery != 0 and duzelitery != 0  and cyfry != 0 and znakispecjalne != 0:
     print(f"Masz {HS_BDMC} i nic nie trzeba zmieniac ")
elif len(password_input) < 14 >= 10 and malelitery != 0 and duzelitery !=0 and cyfry !=0 and znakispecjalne == 0:
     print(f"Masz {HS_MC} oprocz dodania jakiegos znaku specjalnego jest bardzo dobre")
elif len(password_input) < 10 > 6 and malelitery != 0 and duzelitery !=0 and cyfry == 0 and znakispecjalne == 0: 
     print(f"Masz {HS_SR} polecal bym ci skorzystac z naszego programu ponizej")
elif len(password_input) <6  and malelitery != 0 and duzelitery == 0 and cyfry != 0 and znakispecjalne ==0:
     print(f"Masz {HS_WK}, latwo bedzie je z hakowac wiec zalecamy je zmienic za pomoca programu")
elif 1 <=  len(password_input) <6:
     print(f"Posiadasz {HS_CR}, jest to bardzo nie bezpieczne zalecamy natycghmiastowa zmiane hasla")
else:
     print("Masz haslo w ktorym warto wprowadzic pare zmian")
print(f"Ilosc malych liter{wynik1: }, Ilosc duzych liter{wynik2: }, Ilosc cyfr{wynik3: }, Ilosc znakow specjalnych{wynik4: }")

print("to nasze wyniki dotyczace naszej eksperyty")

while True:
               answear =input("Czy chcesz zamknac program [tak|nie]: "). lower()
               if answear == "tak":
                    quit()
               elif answear == "nie":
                    print("Wybrales opcje pozostania w nasze aplikacji wiec zaraz przekierujemy cie dalej")
                    break
               else:
                    print("Nieprawidlowa odpowiedz. Wprowadz 'tak'lub 'nie' ")

          
time.sleep(5)
print("To sa nasze propozycje jakie oferujemy od 1-2 wyswietlone ponizej)")
print("1- Ulepszenie hasla za pomoca konsultanta (ktory poda wskazowki)")
print("2- Generacja nowego hasla(nasz system wygeneruje nowe haslo")

def generate_random_string():
      while True:
          lenght = random.randint(14,35)
          characters = string.ascii_letters + string.digits + string.punctuation
          random_string = ''.join(random.choice(characters) for _ in  range(lenght))
          if 14 <= len(random_string) <= 35:
               return random_string
          
while True:
          opcje = input("ktora z powyszych opcji wybierasz [1|2]: ")
          if opcje == "1":
               print("Oto nasz darmowa infolinia '999-090-909'")
               odp = input("Czy chcesz ocenic moja aplikacje [Tak/Nie]: "). lower()
               if odp == "tak":
                    odp2 = int(input("Ocen od 1 - 5: "))
                    if odp2 >= 1 < 3:
                         print("Dziekujemy za opinie postaramy sie poprawic")
                         time.sleep(3)
                         quit()
                    elif odp2 == 3:
                         print("Dziekujemy za opinie postaramy sie udoskonalic nasz program")
                         time.sleep(3)
                         quit()
                    elif odp2 >= 4 <= 5:
                         print("Dziekujemy za docenienie naszej aplikacji")
                         time.sleep(3)
                    else:
                         print("za wysoka albo zaniska wartosc")        
               elif odp2 == "nie":
                    quit()       
          elif opcje == "2":
               random_string = generate_random_string()
               print(f"Oto Wygenerowane haslo: {random_string}")
               break
          else: 
               print("Wprowadzona wartosc jest nieprawidlowa. Wprowadz [1|2]")