import random

bakiye=int(input("Lütfen bakiyenizi giriniz"))

gelebilecekler1=("7","8","9","1","2","3","4","5","6")
gelebilecekler2=("7","8","9","1","2","3","4","5","6")
gelebilecekler3=("7","8","9","1","2","3","4","5","6")

kazanilan=0

kaybedilen=0

while True:

    a=random.choice(gelebilecekler1)
    b=random.choice(gelebilecekler2)
    c=random.choice(gelebilecekler3)

    d=int(input("Oynayacağınız miktarı giriniz"))

    bakiye=bakiye-d

    if a == "7" and b == "7" and c == "7":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dir sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "6" and b == "6" and c == "6":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dır sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "5" and b == "5" and c == "5":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dir sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "4" and b == "4" and c == "4":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dır sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "3" and b == "3" and c == "3":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}tür sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "2" and b == "2" and c == "2":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dir sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "1" and b == "1" and c == "1":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dir sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "9" and b == "9" and c == "9":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dur sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    elif a == "8" and b == "8" and c == "8":
        print(f"Bilgisayarın seçimi {a}-{b}-{c}dır sonuç: kazandın")
        kazanilan +=1
        kaybedilen +=0
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=4*d + bakiye


    else:
        print(f"Bilgisayarın seçimi {a}-{b}-{c} sonuç: kaybettin")
        kazanilan +=0
        kaybedilen +=1
        print(f"{kazanilan} tur kazandın {kaybedilen} tur kaybettin.{bakiye} TL kaldı")
        bakiye=bakiye - d

    if bakiye ==0:
        break
