class MasakanDaunPisang:
    def __init__(self, kode_masakan, nama, daun_pisang):
        # Konstruktor untuk inisialisasi data masakan
        self._kode_masakan = kode_masakan  # Kode unik masakan
        self._nama = nama                  # Nama masakan
        
        # Association dengan DaunPisang (one-to-one)
        # Setiap masakan menggunakan satu jenis daun pisang tertentu
        self._daun_pisang = daun_pisang    # Objek DaunPisang yang digunakan

    # Getter methods untuk mengakses data masakan
    def get_kode_masakan(self):
        return self._kode_masakan
    
    def get_nama(self):
        return self._nama
    
    def get_daun_pisang(self):
        # Mengembalikan objek daun pisang yang digunakan dalam masakan
        return self._daun_pisang

    # Setter methods untuk mengubah data masakan
    def set_kode_masakan(self, kode_masakan):
        self._kode_masakan = kode_masakan
    
    def set_nama(self, nama):
        self._nama = nama
    
    def set_daun_pisang(self, daun_pisang):
        # Mengubah jenis daun pisang yang digunakan
        self._daun_pisang = daun_pisang