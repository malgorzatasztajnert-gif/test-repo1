# # bool
# # Typ prosty / prymitywny
# import datetime
#
# # prawda = True
# # falsz = False
# #
# # # Bool mogę uzyskać z wyniku metody
# # a = "ABC"
# # sprawdz1 = a.isnumeric()
# # sprawdz2 = a.islower()
# #
# # # Bool mogę uzyskać z operatorów logicznych
# #
# # x = 7 > 4 # większe od
# # y = 8 < 4 # mniejsze od
# # z = 10 >= 10 # większe bądź równe
# # h = 10 <= 12 # mniejsze bądź równe
# # rowne = "abc" == "abcd" # porównanie
#
# # a = 15
# #
# # # Blok kodu if
# # # odpali się jeśli warunek spełniony
# # if a >= 10:
# #     print("zgadza się")
# #     print("kolejna operacja")
# #     print("jeszcze jedna")
# # else:
# #     print("liczba jest za mała")
#
# # typ_konta = "mod"
# #
# # if typ_konta == "admin":
# #     print("witaj w panelu admina")
# # elif typ_konta == "mod":
# #     print("witaj moderatorze")
# # elif typ_konta == "klient":
# #     print("witaj klient")
# # else:
# #     print("nie rozpoznano")
#
#
# koszyk = 198.00
# kod = "ABC2026"
# kraj = "PL"
#
# # if koszyk >= 200 and kod == "ABC2026":
# #     koszyk *= 0.9
# #     print(f"Uzyskałeś rabat!!. Do zapłaty {koszyk} zł")
# # else:
# #     print("Nie udało się uzyskać rabatu")
#
# # if koszyk >= 200 and kod == "ABC2026" and kraj == "PL":
# #     koszyk *= 0.9
# #     print(f"Uzyskałeś rabat!!. Do zapłaty {koszyk} zł")
# # else:
# #     print("Nie udało się uzyskać rabatu")
# #
# #     # if koszyk > 150 or kod == "ABC2026":
# #     #     print("uzyskano rabat")
# #     # else:
# #     #     print("brak rabatu")
# #
# #     login = "admin"
# #     dzien = "sobota"
# #     aktualizacja = True
# #
# #     if login == "admin123" and (dzien == "sobota" or aktualizacja):
# #         print("można przeprowadzić update")
# # user_role = "Modeator"
# # is_logged = True
# #
# # if is_logged == True and user_role == "ADMIN":
# #     print("Witaj w panelu admina")
# # elif is_logged == True and user_role == "Moderator":
# #     print("Witaj w panelu moderatora")
# # elif is_logged == True and user_role == "Użytkownik":
# #     print("Witaj w panelu użytkownika")
# # else:
# #     print("błąd logowania")
#
# #ZAD 2
# user_country = "polska"
# if user_country == "Dania" or user_country=="Niemcy" or user_country=="Czechy":
#     print("Dostawa towaru możliwa")
# else:
#     print("Dostawa towaru niemożliwa")
#
# # ZAD 3
# # 3.
# # Spróbuj napisać zmienną, w której za pomocą Pythona umieścisz informacje o aktualnej godzinie
# #
# # Następnie napisz instrukcję warunkową, która wyświetla powitanie w zależności od pory dnia
# # -Między 6 a 12 "Good Morning"
# # -Między 12 a 18 "Good Afternoon"
# # -Powyżej 18 "Good Evening"
#
# # from dateime import datetime
# # aktualna_godzina = datetime.now()
# #
# #
# # if aktualna_godzina <=12:
# #     print("Good morning")
# # elif aktualna_godzina >12>18:
# #     print("Good Afternoon")
# # else:
# #     print("Good evening")
# #
# # Do prawdy: -99...99, "..",[...], {...}, (...)
# # Do fałszu: 0,"", None,[],{},()
#
# # konwersja = bool(12)
# #
# # print(konwersja)
# #
# # email = "jan@gmail.com"
# #
# # if email:
# #     inicjaly = email[0].upper()
# #     print(inicjaly)
# #
# # # Instrukcja match
# #
# # match(user_role):
# #     case "ADMIN" | "A": # or
# #         print("witaj adminie")
# #     case "MOD":
# #         print("witaj w panelu moderatora")
# #     case "USER":
# #         print("Panel klienta")
# #     case _:
# #         print("Wystąpił błąd")
# #
# #
# # from datetime import datetime
# #
# # month = datetime.now().month
# #
# # miesiac = None
# # match(month):
# #     case 1:
# #         miesiac = "Styczeń"
# #     case 5:
# #         miesiac = "Maj"
# #     case 12:
# #         miesiac = "Grudzień"
# #     case _:
# #         miesiac = "Brak"
# #
# # print(miesiac)
# #
# # # TRY...EXCEPT
# #
# # print("aplikacja działa 1")
# #
# # print("aplikacja działa 2")
# #
# # try:
# #     print("try 1")
# #     print(zmienna)
# #     print("try 2")
# # except:
# #     print("złapałem błąd!")
# # finally:
# #     print("Operacja zakończona")
# #
# # print("aplikacja działa 3")
# #
# # x = input("Podaj liczbę: ")
# #
# # # ktoś może: dzielić przez 0, brak liczby, nic nie podać
# # try:
# #     dzialanie = 100 / float(x)
# #     if float(x) == 7:
# #         raise NameError("Wiadomość błędu")
# #     print(dzialanie)
# # except ZeroDivisionError as e:
# #     print("Nie możesz dzielić przez 0!")
# #     print(e)
# # except ValueError as e:
# #     print("Musisz podać liczbę!")
# #     print(e)
# # except NameError as e:
# #     print("Mój własny błąd! Nie można podac liczby 7")
# #     print(e)
# # except Exception as e:
# #     print("Wystąpił błąd")
# #     print(e)
