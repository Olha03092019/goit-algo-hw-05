class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        # Якщо комірка порожня, просто додаємо пару
        if not self.table[key_hash]:
            self.table[key_hash].append(key_value)
            return True

        # Якщо комірка не порожня — шукаємо ключ
        for pair in self.table[key_hash]:
            if pair[0] == key:
                pair[1] = value  # оновлюємо значення
                return True
        # Якщо ключа не знайшли — додаємо новий
        self.table[key_hash].append(key_value)
        return True

    def get(self, key):
        key_hash = self.hash_function(key)
        for pair in self.table[key_hash]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        key_hash = self.hash_function(key)
        for pair in self.table[key_hash]:
            if pair[0] == key:
                self.table[key_hash].remove(pair)
                return True
        return False

if __name__ == "__main__":

 H = HashTable(5)
 H.insert("apple", 10)
 H.insert("orange", 20)
 H.insert("banana", 30)

 print(H.get("apple"))
 print(H.get("orange"))
 print(H.get("banana"))

 print(H.delete("apple"))
 print(H.delete("orange"))
 print(H.delete("apple"))

