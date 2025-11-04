kalimat = input ("Masukkan kalimat :")
haruf = ""

kalimat = kalimat.lower()

jumlah =0

for karakter in kalimat:
    if karakter:
        jumlah += 1

print (f" jumlah kalimat dalam text adalah : {jumlah}")