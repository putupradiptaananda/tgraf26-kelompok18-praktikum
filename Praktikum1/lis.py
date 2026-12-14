"""Longest Monotonically Increasing Subsequence (LIS)."""
from bisect import bisect_left, bisect_right


def lis_binary(data, strict=True):
    """Binary search O(n log n)."""
    cari = bisect_left if strict else bisect_right
    ekor, idx, prev = [], [], [-1] * len(data)
    for i, x in enumerate(data):
        k = cari(ekor, x)
        if k == len(ekor):
            ekor.append(x)
            idx.append(i)
        else:
            ekor[k], idx[k] = x, i
        prev[i] = idx[k - 1] if k else -1
    hasil = []
    i = idx[-1] if idx else -1
    while i != -1:
        hasil.append(data[i])
        i = prev[i]
    return hasil[::-1]


BATAS_SIMPUL = 5000


def jumlah_simpul(data, strict=True):
    """Hitung vertex tree (termasuk root) tanpa membangunnya."""
    c = [1] * len(data)
    for i in range(len(data) - 1, -1, -1):
        for j in range(i + 1, len(data)):
            if data[j] > data[i] or (not strict and data[j] == data[i]):
                c[i] += c[j]
    return 1 + sum(c)


def bangun_tree(data, strict=True, mulai=-1):
    """Simpul = (indeks, anak). Anak = elemen sesudahnya yang lebih besar."""
    anak = []
    for j in range(mulai + 1, len(data)):
        if mulai == -1 or data[j] > data[mulai] or (not strict and data[j] == data[mulai]):
            anak.append(bangun_tree(data, strict, j))
    return (mulai, anak)


def cetak_tree(data, simpul, awalan=""):
    anak = simpul[1]
    for k, a in enumerate(anak):
        akhir = k == len(anak) - 1
        print(awalan + ("└── " if akhir else "├── ") + str(data[a[0]]))
        cetak_tree(data, a, awalan + ("    " if akhir else "│   "))


def semua_path(data, simpul, jalur=()):
    """Semua path dari root ke daun."""
    if not simpul[1]:
        yield list(jalur)
    for a in simpul[1]:
        yield from semua_path(data, a, jalur + (data[a[0]],))


def parse(teks):
    """Ubah '5, 2 8' menjadi [5, 2, 8]."""
    angka = []
    for t in teks.replace(",", " ").split():
        x = float(t)
        if x != x or abs(x) == float("inf"):
            raise ValueError(f"'{t}' bukan angka yang valid")
        angka.append(int(x) if x.is_integer() else x)
    if not angka:
        raise ValueError("data kosong")
    return angka


def input_data():
    return parse(input("\nMasukkan angka (pisahkan spasi/koma): "))


def main():
    print("=== Longest Monotonically Increasing Subsequence ===")
    while True:
        try:
            data = input_data()
            strict = input("Harus naik ketat (angka sama tidak dihitung)? [Y/n]: ").strip().lower() != "n"
            total = jumlah_simpul(data, strict) if len(data) <= 2000 else None
            if total and total <= BATAS_SIMPUL:
                tree = bangun_tree(data, strict)
                if input("Tampilkan tree? [Y/n]: ").strip().lower() != "n":
                    print("(root)")
                    cetak_tree(data, tree)
                print(f"\nVertex v = {total}, edge e = v - 1 = {total - 1}")
                path = list(semua_path(data, tree))
                panjang = max(map(len, path))
                semua = list(dict.fromkeys(tuple(p) for p in path if len(p) == panjang))
                isi = "\n".join(f"  {list(p)}" for p in semua)
            else:
                print("Tree terlalu besar, memakai metode O(n log n) (satu solusi).")
                hasil = lis_binary(data, strict)
                panjang, isi = len(hasil), f"  {hasil}"
            laporan = f"Data    : {data}\nPanjang : {panjang}\nLIS     :\n{isi}\n"
            print("\n" + laporan)
        except ValueError as e:
            print("Error:", e)
        except (EOFError, KeyboardInterrupt):
            break
        if input("\nCoba lagi? [Y/n]: ").strip().lower() == "n":
            break


if __name__ == "__main__":
    main()