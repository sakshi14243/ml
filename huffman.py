import heapq

# A class to represent a node in the Huffman Tree
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Comparison operators for priority queue
    def __lt__(self, other):
        return self.freq < other.freq

# Function to generate Huffman Codes recursively
def generate_codes(node, current_code, codes):
    if node is None:
        return

    # If leaf node, store the code
    if node.char is not None:
        codes[node.char] = current_code
        return

    # Traverse left (add '0') and right (add '1')
    generate_codes(node.left, current_code + "0", codes)
    generate_codes(node.right, current_code + "1", codes)

# Huffman Encoding function
def huffman_encoding(characters, frequencies):
    # Step 1: Create a priority queue (min heap)
    heap = []
    for i in range(len(characters)):
        heapq.heappush(heap, Node(characters[i], frequencies[i]))

    # Step 2: Build Huffman Tree
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        # Combine two smallest nodes
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    # Step 3: Generate Huffman Codes
    root = heap[0]
    codes = {}
    generate_codes(root, "", codes)
    return codes

# --- Main Program ---
n = int(input("Enter number of characters: "))
characters = []
frequencies = []

for i in range(n):
    ch = input(f"Enter character {i+1}: ")
    freq = int(input(f"Enter frequency of '{ch}': "))
    characters.append(ch)
    frequencies.append(freq)

codes = huffman_encoding(characters, frequencies)

print("\nHuffman Codes for each character:")
for ch in codes:
    print(f"{ch} → {codes[ch]}")
