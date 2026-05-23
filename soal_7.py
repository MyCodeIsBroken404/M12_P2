class Sekolah:
    def __init__(self,lokasi):
        self.lokasi = lokasi

    def describe(self):
        return 'Deskripsi kosong'
    
class SD(Sekolah):
    def __init__(self, nama, lokasi):
        super().__init__(lokasi)
        self.nama = nama

    def describe(self):
        return f"SD:\n{self.nama}\n{self.lokasi}"

class SMP(Sekolah):
    def __init__(self, nama, lokasi):
        super().__init__(lokasi)
        self.nama = nama

    def describe(self):
        return f"SMP:\n{self.nama}\n{self.lokasi}"
    

s1 = Sekolah('Jakarta')
print(s1.describe())

s2 = SD('SD Alpha 3','Surabaya')
print(s2.describe())

s3 = SMP('SMP Beta 17','Bandung')
print(s3.describe())