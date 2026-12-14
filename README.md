# Knights Tour

Penyelesaian masalah Knights Tour. Awalnya menggunakan backtracking dan rekursi dengan Warnsdoff, tetapi program mengalami hang. Sebab itu, algoritma diubah menjadi non-rekursi.

Intinya, jika algoritma ini mencapai ujung sebuah tree yang bukan merupakan solusi, maka dia akan mengulang dari awal. Setiap jalan buntu akan menginisiasi build baru. Untuk membuat perbedaan pada sebuah build, terdapat variabel acak (random) pada heuristik Warnsdoff, di mana jika ada pilihan langkah seri, maka langkah yang dipilih akan diacak.

Karena algoritma ini bersifat iteratif, maka program ini dapat dibatasi jumlah iterasi yang dilakukan, di mana jumlah iterasi yang diperlukan untuk menyelesaikan masalah ini hanya 64. Hal ini mengatasi masalah hang yang terjadi pada algoritma sebelumnya.
