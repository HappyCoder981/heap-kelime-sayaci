import re

class Node:
    """Heap içinde tutulacak her bir kelime düğümü."""
    def __init__(self, word, frequency=1):
        self.word = word
        self.frequency = frequency

class CustomHeap:
    """2 ayrı anahtara göre çalışan özel Heap yapısı."""
    def __init__(self):
        self.heap = []
        self.indices = {}

    def compare(self, node1, node2):
        """
        1. Kural: Kelimenin ilk harfi (A'dan Z'ye alfabetik sıralama - Min Heap)
        2. Kural: İlk harfler aynıysa, bulunma sayısı fazla olan üstte (Max Heap)
        3. Kural: İkisi de aynıysa tam kelimenin alfabetik sırası (Tutarlılık için)
        """
        char1 = node1.word[0]
        char2 = node2.word[0]

        if char1 != char2:
            return char1 < char2  
        
        if node1.frequency != node2.frequency:
            return node1.frequency > node2.frequency  
        
        return node1.word < node2.word 

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.indices[self.heap[i].word] = i
        self.indices[self.heap[j].word] = j

    def sift_up(self, idx):
        while idx > 0:
            parent_idx = (idx - 1) // 2
            if self.compare(self.heap[idx], self.heap[parent_idx]):
                self.swap(idx, parent_idx)
                idx = parent_idx
            else:
                break

    def sift_down(self, idx):
        n = len(self.heap)
        while True:
            left_idx = 2 * idx + 1
            right_idx = 2 * idx + 2
            highest_priority_idx = idx

            if left_idx < n and self.compare(self.heap[left_idx], self.heap[highest_priority_idx]):
                highest_priority_idx = left_idx
                
            if right_idx < n and self.compare(self.heap[right_idx], self.heap[highest_priority_idx]):
                highest_priority_idx = right_idx

            if highest_priority_idx != idx:
                self.swap(idx, highest_priority_idx)
                idx = highest_priority_idx
            else:
                break

    def process_word(self, word):
        if word in self.indices:
            idx = self.indices[word]
            self.heap[idx].frequency += 1
            self.sift_up(idx)
        else:
            new_node = Node(word)
            self.heap.append(new_node)
            idx = len(self.heap) - 1
            self.indices[word] = idx
            self.sift_up(idx)

    def pop(self):
        if not self.heap:
            return None
            
        root = self.heap[0]
        last_node = self.heap.pop()
        
        del self.indices[root.word]
        
        if self.heap:
            self.heap[0] = last_node
            self.indices[last_node.word] = 0
            self.sift_down(0)
            
        return root

def main():
    print("=== Kelime Frekans Sayacı (Heap Yapısı ile) ===")
    
    # 1. İSTER: Program dosya yolunu kullanıcıdan almalıdır
    file_path = input("Lütfen okunacak txt dosyasının yolunu giriniz (örnek: sehirler.txt): ")
    
    word_heap = CustomHeap()

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                # Kelimeleri ayır ve hepsini küçük harfe çevir
                words = re.findall(r'\b\w+\b', line.lower())
                for word in words:
                    word_heap.process_word(word)
    except FileNotFoundError:
        print(f"\nHata: '{file_path}' adlı dosya bulunamadı. Lütfen yolu kontrol edin.")
        return

    # 2. İSTER: Sonuçları A-Z ve frekansa göre metin olarak yazdırmalıdır
    print("\n" + "="*40)
    print(f"{'KELİME':<20} | {'GEÇİŞ SAYISI':<15}")
    print("="*40)
    
    # Heap'ten elemanları tek tek çekmek (pop), yapısı gereği bize otomatik olarak
    # en yüksek öncelikli elemanları (Önce A harfi, sonra en çok geçenler) sırayla verecektir.
    while True:
        node = word_heap.pop()
        if not node:
            break
        print(f"{node.word.capitalize():<20} | {node.frequency:<15}")
        
    print("="*40)

if __name__ == "__main__":
    main()