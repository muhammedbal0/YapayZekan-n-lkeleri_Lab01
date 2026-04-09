# -*- coding: utf-8 -*-
"""
UCS (Uniform Cost Search) - Kampus Kurye Rotalamasi
=====================================================
Dugumler : A(Kutuphane), B(Yemekhane), C(Muhendislik),
           D(Yurt), E(Saglik Merkezi), F(Spor Salonu)
Baslangic: A   Hedef: F
Esit maliyette -> dusuk g once, sonra alfabetik sira.
"""

import heapq
import sys
import io

# stdout'u UTF-8 olarak ayarla (Windows uyumlulugu)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# --------------------------------------------------
# 1) Graf tanimi (cift yonlu, agirlikli)
# --------------------------------------------------
graph = {
    'A': [('B', 2), ('C', 5), ('D', 1)],
    'B': [('A', 2), ('C', 2), ('E', 4)],
    'C': [('A', 5), ('B', 2), ('D', 2), ('F', 7)],
    'D': [('A', 1), ('C', 2), ('E', 3), ('F', 12)],
    'E': [('B', 4), ('D', 3), ('F', 5)],
    'F': [('C', 7), ('D', 12), ('E', 5)],
}

# Dugum etiketleri
labels = {
    'A': 'Kutuphane',
    'B': 'Yemekhane',
    'C': 'Muhendislik',
    'D': 'Yurt',
    'E': 'Saglik Merkezi',
    'F': 'Spor Salonu',
}


# --------------------------------------------------
# 2) UCS Algoritmasi
# --------------------------------------------------
def ucs(graph, start, goal):
    """
    Uniform Cost Search.

    Oncelik kuyrugu elemani: (g_cost, node, path)
      - g_cost : baslangictan bu dugume kadar toplam maliyet
      - node   : mevcut dugum
      - path   : baslangictan bu dugume kadar izlenen yol

    Esit g_cost durumunda Python'un tuple karsilastirmasi
    otomatik olarak alfabetik siraya bakar (str karsilastirmasi).
    """

    # Oncelik kuyrugu: (maliyet, dugum, yol)
    frontier = []
    heapq.heappush(frontier, (0, start, [start]))

    # Ziyaret edilen dugumler (en dusuk maliyetle kesinlesenler)
    explored = set()

    # Adim sayaci
    step = 0

    print("=" * 65)
    print("  UCS -- Kampus Kurye Rotalamasi  (A -> F)")
    print("=" * 65)
    print()

    while frontier:
        # En dusuk maliyetli dugumu kuyruktan cikar
        g, current, path = heapq.heappop(frontier)

        step += 1
        print(f"Adim {step}: Kuyruktan cikarilan -> "
              f"{current}({labels[current]}), g = {g}, "
              f"Yol = {' -> '.join(path)}")

        # Hedefe ulasildiysa sonucu dondur
        if current == goal:
            print()
            print("-" * 65)
            print(f"  HEDEF BULUNDU!  Adim sayisi: {step}")
            print("-" * 65)
            return path, g

        # Daha once kesinlesmis dugumu atla
        if current in explored:
            print(f"       ('{current}' zaten kesinlesmis -- atlaniyor)")
            continue

        explored.add(current)

        # Komsulari genislet
        neighbors_info = []
        for neighbor, cost in graph[current]:
            if neighbor not in explored:
                new_g = g + cost
                heapq.heappush(frontier, (new_g, neighbor, path + [neighbor]))
                neighbors_info.append(f"{neighbor}(g={new_g})")

        if neighbors_info:
            print(f"       Kuyruga eklenen komsular: {', '.join(neighbors_info)}")
        else:
            print(f"       Eklenecek yeni komsu yok.")

        # Kuyrugun anlik durumu
        queue_snapshot = sorted(frontier)
        queue_str = ", ".join(
            f"[{n}, g={c}, yol={'->'.join(p)}]"
            for c, n, p in queue_snapshot
        )
        print(f"       Kuyruk durumu: {queue_str}")
        print()

    # Yol bulunamazsa
    return None, float('inf')


# --------------------------------------------------
# 3) Calistir ve sonuclari yazdir
# --------------------------------------------------
if __name__ == "__main__":
    path, cost = ucs(graph, 'A', 'F')

    print()
    if path:
        named_path = " -> ".join(f"{n}({labels[n]})" for n in path)
        print("=" * 65)
        print("  SONUC")
        print("=" * 65)
        print(f"  En kisa yol    : {named_path}")
        print(f"  Toplam maliyet : {cost} dakika")
        print("=" * 65)
    else:
        print("Yol bulunamadi!")
