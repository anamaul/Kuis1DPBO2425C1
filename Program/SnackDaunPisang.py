class SnackDaunPisang:
    def __init__(self, kode_snack, nama, daun_pisang):
        # Konstruktor untuk inisialisasi data snack/camilan
        self._kode_snack = kode_snack  # Kode unik snack
        self._nama = nama              # Nama snack
        
        # Association dengan DaunPisang
        # Setiap snack menggunakan satu jenis daun pisang
        self._daun_pisang = daun_pisang  # Objek DaunPisang yang digunakan

    # Getter methods untuk mengakses data snack
    def get_kode_snack(self):
        return self._kode_snack
    
    def get_nama(self):
        return self._nama
    
    def get_daun_pisang(self):
        # Mengembalikan objek daun pisang yang digunakan dalam snack
        return self._daun_pisang

    # Setter methods untuk mengubah data snack
    def set_kode_snack(self, kode_snack):
        self._kode_snack = kode_snack
    
    def set_nama(self, nama):
        self._nama = nama
    
    def set_daun_pisang(self, daun_pisang):
        # Mengubah jenis daun pisang yang digunakan
        self._daun_pisang = daun_pisang