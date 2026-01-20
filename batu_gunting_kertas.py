import random

pemain = (input("pilih batu, gunting atau kertas : "))
komputer = random.choice(["batu","gunting", "kertas"])
print("kamu memilih",pemain)
print("komputer memilih",komputer)

if pemain == komputer:
    print("hasil seri")

elif pemain == "batu":
    if komputer == "gunting":
        print("kamu menang")
    else:
        print("kamu kalah")

elif pemain == "gunting":
    if komputer == "kertas":
        print("kamu menang")
    else:
        print("kamu kalah")

elif pemain == "kertas":
    if komputer == "batu":
        print("kamu menang")
    else:
        print("kamu kalah")                   