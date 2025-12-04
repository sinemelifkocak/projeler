import time

# bubble kısmı
def bubble_sort(arr):
    adim = 0
    n = len(arr)
    basla = time.time()

    for i in range(n):
        for j in range(0, n - i - 1):
            adim += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    bitis = time.time()
    return arr, adim, bitis - basla


# selection kısmı
def selection_sort(arr):
    adim = 0
    n = len(arr)
    basla = time.time()

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            adim += 1
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    bitis = time.time()
    return arr, adim, bitis - basla


dosya_adi = input("Sayı listesinin olduğu txt dosyası: ")

# dosyayyı okicak
with open(dosya_adi, "r") as f:
    sayilar = list(map(int, f.read().split()))

# algoritmalar çalışıyo
bubble_sirali, bubble_adim, bubble_sure = bubble_sort(sayilar.copy())
selection_sirali, selection_adim, selection_sure = selection_sort(sayilar.copy())

#rapot
with open("rapor.txt", "w") as rapor:
    rapor.write("SIRALAMA ALGORTIMALARI KARŞILAŞTIRMA RAPORU\n")
    rapor.write("=========================================\n\n")

    rapor.write(f"Asıl Liste: {sayilar}\n\n")

    rapor.write("---- BUBBLE SORT ----\n")
    rapor.write(f"Sıralı Liste: {bubble_sirali}\n")
    rapor.write(f"Adım Sayısı: {bubble_adim}\n")
    rapor.write(f"Geçen Süre: {bubble_sure:.8f} saniye\n\n")

    rapor.write("---- SELECTION SORT ----\n")
    rapor.write(f"Sıralı Liste: {selection_sirali}\n")
    rapor.write(f"Adım Sayısı: {selection_adim}\n")
    rapor.write(f"Geçen Süre: {selection_sure:.8f} saniye\n\n")

    rapor.write("==== KARŞILAŞTIRMA ====\n")
    rapor.write(f"Bubble Sort daha hızlı mı? : {bubble_sure < selection_sure}\n")
    rapor.write(f"Selection Sort daha az adım attı mı? : {selection_adim < bubble_adim}\n")

print("Rapor oldu: rapor.txt")
