n = int(input("Number of deposit: "))
kas = {}

for number in range(n):
    data = input().split()
    nama = data [0]
    uang = int(data[1])

    if nama in kas:
        kas[nama]+=uang
    else:
        kas[nama]=uang

total = 0
juara = ""
terbesar = 0

for nama in kas:
    print(f"{nama}:{kas[nama]}")
    total += kas[nama]
    if kas[nama] > terbesar:
        terbesar = kas [nama]
        juara = nama

print (f"Total cash: {total}")
print (f"Top contributor: {juara} {terbesar}")