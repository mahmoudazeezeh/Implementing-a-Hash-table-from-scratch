class HashTable:
    def __init__(self, m=8):
        self.m = self._np(m)
        self.a = [None]*self.m
        self.n = 0
        self.t = object()

    def _np(self, x):
        def p(y):
            if y < 2:
                return False
            if y % 2 == 0:
                return y == 2
            i = 3
            while i*i <= y:
                if y % i == 0:
                    return False
                i += 2
            return True
        y = max(2, x)
        while not p(y):
            y += 1
        return y

    def _h(self, k):
        return hash(k) % self.m

    def _lf(self):
        return self.n / self.m

    def _rehash(self, nm):
        b = [None]*nm
        om, oa = self.m, self.a
        self.m, self.a, self.n = nm, b, 0
        for e in oa:
            if e and e is not self.t:
                self.insert(e[0], e[1])

    def insert(self, k, v):
        if self._lf() > 0.7:
            self._rehash(self._np(self.m*2))
        i = 0
        j = self._h(k)
        d = -1
        while i < self.m:
            r = (j + i*i) % self.m
            e = self.a[r]
            if e is None:
                if d != -1:
                    r = d
                self.a[r] = (k, v)
                self.n += 1
                return
            if e is self.t:
                if d == -1:
                    d = r
            else:
                if e[0] == k:
                    self.a[r] = (k, v)
                    return
            i += 1
        self._rehash(self._np(self.m*2))
        self.insert(k, v)

    def search(self, k):
        i = 0
        j = self._h(k)
        while i < self.m:
            r = (j + i*i) % self.m
            e = self.a[r]
            if e is None:
                return None
            if e is not self.t and e[0] == k:
                return e[1]
            i += 1
        return None

    def delete(self, k):
        i = 0
        j = self._h(k)
        while i < self.m:
            r = (j + i*i) % self.m
            e = self.a[r]
            if e is None:
                return False
            if e is not self.t and e[0] == k:
                self.a[r] = self.t
                self.n -= 1
                return True
            i += 1
        return False

if __name__ == "__main__":
    h = HashTable()
    h.insert("a", 1)
    h.insert("b", 2)
    h.insert("c", 3)
    print(h.search("b"))
    h.delete("b")
    print(h.search("b"))
