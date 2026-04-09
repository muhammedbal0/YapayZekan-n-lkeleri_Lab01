# -*- coding: utf-8 -*-
"""
A* -- Acil Servise En Hizli Yol
=================================
Dugumler : S(Baslangic), A, B, C, D, E, F, H(Hastane/Hedef)
Baslangic: S   Hedef: H
Esit f=g+h durumunda -> dusuk g once, sonra alfabetik sira.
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
    'S': [('A', 2), ('B', 4)],
    'A': [('S', 2), ('C', 2), ('D', 5)],
    'B': [('S', 4), ('D', 1), ('E', 7)],
    'C': [('A', 2), ('D', 2), ('F', 4)],
    'D': [('A', 5), ('B', 1), ('C', 2), ('F', 3), ('E', 2), ('H', 7)],
    'E': [('B', 7), ('D', 2), ('H', 3)],
    'F': [('C', 4), ('D', 3), ('H', 4)],
    'H': [('D', 7), ('E', 3), ('F', 4)],
}

# Dugum etiketleri
labels = {
    'S': 'Baslangic',
    'A': 'A',
    'B': 'B',
    'C': 'C',
    'D': 'D',
    'E': 'E',
    'F': 'F',
    'H': 'Hastane',
}

# --------------------------------------------------
# 2) Sezgisel fonksiyon h(n)
#    Kabul edilebilir ve tutarli (consistent)
# --------------------------------------------------
heuristic = {
    'S': 9,
    'A': 8,
    'B': 5,
    'C': 6,
    'D': 4,
    'E': 2,
    'F': 3,
    'H': 0,
}


# --------------------------------------------------
# 3) A* Algoritmasi
# --------------------------------------------------
def astar(graph, heuristic, start, goal):
    """
    A* Search Algorithm.

    Oncelik kuyrugu elemani: (f, g, node, path)
      - f    = g + h(n)  (tahmini toplam maliyet)
      - g    : baslangictan bu dugume kadar gercek maliyet
      - node : mevcut dugum
      - path : baslangictan bu dugume kadar izlenen yol

    Esitlik bozma kurali (tie-breaking):
      1) Dusuk f once
      2) Esit f ise dusuk g once
      3) Hala esit ise alfabetik dugum once
    Python tuple karsilastirmasi bu siralmayi otomatik saglar.
    """

    # Oncelik kuyrugu: (f, g, dugum, yol)
    frontier = []
    f_start = 0 + heuristic[start]
    heapq.heappush(frontier, (f_start, 0, start, [start]))

    # Kesinlesen dugumler
    explored = set()

    # Genisletme sirasi
    expansion_order = []

    step = 0

    print("=" * 70)
    print("  A* -- Acil Servise En Hizli Yol  (S -> H)")
    print("=" * 70)
    print()
    print(f"  Sezgisel degerler h(n):")
    for node in sorted(heuristic.keys()):
        print(f"    h({node}) = {heuristic[node]}")
    print()
    print("-" * 70)
    print()

    while frontier:
        # En dusuk f'li dugumu kuyruktan cikar
        f, g, current, path = heapq.heappop(frontier)

        step += 1
        h_val = heuristic[current]
        print(f"Adim {step}: Kuyruktan cikarilan -> "
              f"{current}({labels[current]}), "
              f"f = {f} (g={g} + h={h_val}), "
              f"Yol = {' -> '.join(path)}")

        # Hedefe ulasildiysa sonucu dondur
        if current == goal:
            expansion_order.append(current)
            print()
            print("-" * 70)
            print(f"  HEDEF BULUNDU!  Adim sayisi: {step}")
            print("-" * 70)
            return path, g, expansion_order

        # Daha once kesinlesmis dugumu atla
        if current in explored:
            print(f"       ('{current}' zaten kesinlesmis -- atlaniyor)")
            continue

        explored.add(current)
        expansion_order.append(current)

        # Komsulari genislet
        neighbors_info = []
        for neighbor, cost in graph[current]:
            if neighbor not in explored:
                new_g = g + cost
                new_f = new_g + heuristic[neighbor]
                heapq.heappush(frontier, (new_f, new_g, neighbor, path + [neighbor]))
                neighbors_info.append(
                    f"{neighbor}(g={new_g}, h={heuristic[neighbor]}, f={new_f})"
                )

        if neighbors_info:
            print(f"       Kuyruga eklenen komsular:")
            for info in neighbors_info:
                print(f"         {info}")
        else:
            print(f"       Eklenecek yeni komsu yok.")

        # Kuyrugun anlik durumu
        queue_snapshot = sorted(frontier)
        print(f"       Kuyruk durumu:")
        for ff, gg, nn, pp in queue_snapshot:
            print(f"         [{nn}, f={ff} (g={gg}+h={heuristic[nn]}), "
                  f"yol={'->'.join(pp)}]")
        print()

    # Yol bulunamazsa
    return None, float('inf'), expansion_order


# --------------------------------------------------
# 4) Calistir ve sonuclari yazdir
# --------------------------------------------------
if __name__ == "__main__":
    path, cost, expansion_order = astar(graph, heuristic, 'S', 'H')

    print()
    if path:
        named_path = " -> ".join(f"{n}({labels[n]})" for n in path)
        print("=" * 70)
        print("  SONUC")
        print("=" * 70)
        print(f"  En iyi yol         : {named_path}")
        print(f"  Toplam maliyet     : {cost} dakika")
        print(f"  Genisletme sirasi  : {' -> '.join(expansion_order)}")
        print()

        # Yol uzerindeki maliyet detayi
        print("  Maliyet detayi:")
        total = 0
        for i in range(len(path) - 1):
            src = path[i]
            dst = path[i + 1]
            # Kenar maliyetini bul
            edge_cost = None
            for neighbor, c in graph[src]:
                if neighbor == dst:
                    edge_cost = c
                    break
            total += edge_cost
            print(f"    {src} -> {dst} : {edge_cost} dakika")
        print(f"    {'':>13} Toplam : {total} dakika")
        print("=" * 70)
    else:
        print("Yol bulunamadi!")
