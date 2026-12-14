# Largest Monotonically Increasing Subsequence

Program mencari subsequence naik terpanjang dari urutan bilangan dengan metode **tree**.

## Menjalankan program

Butuh Python 3, tanpa library tambahan.

```bash
python3 lis.py
```

Di Windows, gunakan `python lis.py`.

## Alur penggunaan

1. **Masukkan angka**, dipisahkan spasi atau koma. Contoh: `4 1 13 7 0 2 8 11 3`
2. **Naik ketat? `[Y/n]`**
   - `Y` atau Enter: angka yang sama tidak boleh berurutan dalam hasil.
   - `n`: angka yang sama boleh ikut.
3. **Tampilkan tree? `[Y/n]`**
   - `Y` atau Enter: tree ditampilkan.
   - `n`: tree dilewati.
4. **Lihat hasil:** jumlah vertex dan edge, data, panjang LIS, dan semua solusinya.
5. **Coba lagi? `[Y/n]`** Tekan Enter untuk mengulang, atau `n` untuk keluar.

## Contoh hasil

```
Vertex v = 49, edge e = v - 1 = 48

Data    : [4, 1, 13, 7, 0, 2, 8, 11, 3]
Panjang : 4
LIS     :
  [4, 7, 8, 11]
  [1, 7, 8, 11]
  [1, 2, 8, 11]
  [0, 2, 8, 11]
```

## Cara kerja

1. Root dibuat kosong, lalu setiap bilangan menjadi anaknya.
2. Anak sebuah simpul adalah semua bilangan sesudahnya yang lebih besar (atau sama, jika tidak naik ketat).
3. LIS adalah path terpanjang dari root ke daun.
4. Karena berbentuk tree, berlaku e = v − 1.

## Catatan

- Jika tree lebih dari 5.000 simpul, atau data lebih dari 2.000 angka, program memakai metode O(n log n). Tree, v, dan e tidak ditampilkan, dan hanya satu solusi yang diberikan.
- Jika input bukan angka atau kosong, program menampilkan pesan error dan menawarkan untuk mencoba lagi.
