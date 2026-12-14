# Knights Tour

## Algoritma

Penyelesaian masalah Knights Tour. Awalnya menggunakan backtracking dan rekursi dengan Warnsdoff, tetapi program mengalami hang. Sebab itu, algoritma diubah menjadi non-rekursi.

Intinya, jika algoritma ini mencapai ujung sebuah tree yang bukan merupakan solusi, maka dia akan mengulang dari awal. Setiap jalan buntu akan menginisiasi build baru. Untuk membuat perbedaan pada sebuah build, terdapat variabel acak (random) pada heuristik Warnsdoff, di mana jika ada pilihan langkah seri, maka langkah yang dipilih akan diacak.

Karena algoritma ini bersifat iteratif, maka program ini dapat dibatasi jumlah iterasi yang dilakukan, di mana jumlah iterasi yang diperlukan untuk menyelesaikan masalah ini hanya 64. Hal ini mengatasi masalah hang yang terjadi pada algoritma sebelumnya.

## Alur program

### Penggunaan

Perlu Python 3.15.1 atau versi terbaru. Untuk menjalankan program, gunakan perintah:

```
# Di dalam direktori Praktikum2
python main.py
```

### Input

Input berupa posisi awal kuda dalam format (x,y) dengan x dan y adalah integer antara 0 sampai 7, yang dipilih melaluli GUI. User dapat memilih jenis tour yang diinginkan, yaitu closed tour atau open tour.

### Output

Output berupa langkah-langkah yang diambil oleh kuda untuk menyelesaikan tour, yang dilambangkan dengan panah pada GUI, seperti pada PPT.
