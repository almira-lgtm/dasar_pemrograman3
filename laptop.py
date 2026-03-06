harga_laptop = int(input("sabaraha ? "))
tabungan_perbulan = int(input("tabungan mnh sabaraha ? "))
total_bulan_yang_dibutuhkan = harga_laptop/ tabungan_perbulan
total_tahun = total_bulan_yang_dibutuhkan/12
print(f"bulan yang dibutuhkan dengan harga Rp{harga_laptop:,} dengan tabungan Rp{tabungan_perbulan:,} adalah {total_bulan_yang_dibutuhkan} bulan atau {total_tahun:.2f} tahun")