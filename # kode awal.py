# kode awal

def p(a, b):
    return a * b

def d(x):
    if x > 100000:
        return x * 0.1
    else:
        return 0

def t(x):
    return x * 0.05

def z(a, b, c):
    total = 0
    
    # barang 1
    x1 = a * b
    if x1 > 100000:
        x1 = x1 - (x1 * 10 / 100)
    else:
        x1 = x1
    pajak1 = x1 * 5 / 100
    total = total + x1 + pajak1

    # barang 2 (duplikasi)
    x2 = a * b
    if x2 > 100000:
        x2 = x2 - (x2 * 10 / 100)
    else:
        x2 = x2
    pajak2 = x2 * 5 / 100
    total = total + x2 + pajak2

    # barang 3 (duplikasi lagi)
    x3 = a * b
    if x3 > 100000:
        x3 = x3 - (x3 * 10 / 100)
    else:
        x3 = x3
    pajak3 = x3 * 5 / 100
    total = total + x3 + pajak3

    print("hasil:", total)


def jalan():
    print("Program Kasir")
    a = int(input("harga: "))
    b = int(input("jumlah: "))
    c = 0
    
    z(a, b, c)

    # kode tidak perlu
    if a > 0:
        pass
    else:
        pass

    # variabel tidak terpakai
    test = 123

jalan()