"""
Nama file: code_set_4.py

Tujuan program:
Menghitung kuadrat dari bilangan b apabila parameter a bernilai True dan b lebih besar dari 0.

Fitur utama:
1. Menyediakan fungsi untuk menghitung kuadrat bilangan.
2. Mengembalikan nilai 0 jika syarat perhitungan tidak terpenuhi.
3. Menampilkan contoh penggunaan fungsi menggunakan data dari sebuah list.

Identitas penulis:
Sekar Maulia

Tanggal pembaruan terakhir:
12 maret 2026
"""
def calc(a, b):
    """Hitung kuadrat dari bilangan jika syarat terpenuhi.

    Periksa apakah parameter a bernilai True dan b lebih besar dari 0,
    kemudian kembalikan hasil kuadrat dari b.

    Parameter:
        a (bool): Menunjukkan apakah proses perhitungan diaktifkan.
        b (int): Bilangan yang akan dihitung kuadratnya.

    Nilai return:
        int: Hasil kuadrat dari b jika a True dan b > 0,
        jika tidak maka mengembalikan nilai 0.

    Contoh pemanggilan fungsi:
        calc(True, 4)
        calc(True, -3)
    """
    if a:
        if b > 0:
            return b*b
    return 0


x = [1, 2, -3]
print(calc(True, x[2]))
