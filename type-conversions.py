#x = input('1.sayı')
#y = input('2.sayı')

#toplam = int(x) + int(y)
#print(toplam) 




x = 3
y= 5.2
name = "Omer"
isStudent = True

#print(type(x))
#print(type(y))
#print(type(name))
#print(type(isStudent))

x = float(x)
print(x)
print(type(x))

#y = int(y)
#print(y)
#print(type(y))

result = x + y
print(result)
print(type(result))

#isStudent = str(isStudent)
#print(isStudent)
#print(type(isStudent))

isStudent = int(isStudent)
print(isStudent)
print(type(isStudent))



#yaricap = input("yarıçapı giriniz: ")
#alan = 3.14 *float(yaricap) ** 2
#print("alan:  ",alan)

#cevre = 2 * 3.14 * float(yaricap)
#print("çevre: ", cevre)


p = 3.14
r = float(input("yarıçapı giriniz: "))
r = float(input("cevreyi giriniz: "))
alan = p * (r ** 2)
cevre= 2 * float(p * r)
print("alan: "+ str(alan) + "cevre: "+ str(cevre))
