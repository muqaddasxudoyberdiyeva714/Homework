import time

javob = input("Taymerni ishga tushirasizmi? ")

if javob.lower() == "ha":
    for i in range(20, 0, -1):
        print(i)
        time.sleep(1)

    print("Vaqt tugadi!")
else:
    print("Taymer ishga tushirilmadi.")