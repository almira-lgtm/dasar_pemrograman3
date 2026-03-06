uang_saya = 176000
sisa100ribu = uang_saya % 100000
pecahan100ribu = uang_saya // 100000

print(f"sisa uangnya Rp{sisa100ribu:,}")
print("uang Rp100,000 ada ",pecahan100ribu,"lembar")

sisa_uang_saya = sisa100ribu
sisa50ribu = sisa_uang_saya % 50000
pecahan50ribu = sisa_uang_saya // 50000

print(f"sisa uangnya Rp{sisa_uang_saya:,}")
print("uang Rp50,000 ada ",pecahan50ribu,"lembar")

sisa_uang_saya_lagi = sisa50ribu
sisa20ribu = sisa_uang_saya_lagi % 20000
pecahan20ribu = sisa_uang_saya_lagi // 20000

print(f"sisa uangnya Rp{sisa_uang_saya_lagi:,}")
print("uang Rp20,000 ada ",pecahan20ribu,"lembar")

sisa_uang_saya_lagi_lagi = sisa20ribu
sisa5ribu = sisa_uang_saya_lagi_lagi % 5000
pecahan5ribu = sisa_uang_saya_lagi_lagi // 5000

print(f"sisa uangnya Rp{sisa_uang_saya_lagi_lagi:,}")
print("uang Rp5,000 ada ",pecahan5ribu,"lembar")

sisa_uang_saya_lagi_lagi_lagi = sisa5ribu
sisa1ribu = sisa_uang_saya_lagi_lagi_lagi % 1000
pecahan1ribu = sisa_uang_saya_lagi_lagi_lagi // 1000

print(f"sisa uangnya Rp{sisa_uang_saya_lagi_lagi_lagi:,}")
print("uang Rp1,000 ada ",pecahan1ribu,"lembar")