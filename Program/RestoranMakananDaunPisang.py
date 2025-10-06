class RestoranMakananDaunPisang:
    def __init__(self, kode_restoran, nama, list_masakan_daun_pisang, list_snack_daun_pisang):
        # Konstruktor untuk inisialisasi data restoran
        self._kode_restoran = kode_restoran  # Kode unik restoran
        self._nama = nama                    # Nama restoran
        
        # Multiple Aggregation relationships
        # Restoran menyajikan berbagai macam masakan dan snack
        self._list_masakan_daun_pisang = list_masakan_daun_pisang # List MasakanDaunPisang
        self._list_snack_daun_pisang = list_snack_daun_pisang     # List SnackDaunPisang

    # Getter methods untuk mengakses data restoran
    def get_kode_restoran(self):
        return self._kode_restoran
    
    def get_nama(self):
        return self._nama
    
    def get_list_masakan_daun_pisang(self):
        # Mengembalikan daftar masakan yang disajikan
        return self._list_masakan_daun_pisang
    
    def get_list_snack_daun_pisang(self):
        # Mengembalikan daftar snack yang disajikan
        return self._list_snack_daun_pisang

    # Setter methods untuk mengubah data restoran
    def set_kode_restoran(self, kode_restoran):
        self._kode_restoran = kode_restoran
    
    def set_nama(self, nama):
        self._nama = nama
    
    def set_list_masakan_daun_pisang(self, list_masakan_daun_pisang):
        # Mengubah menu masakan yang disajikan
        self._list_masakan_daun_pisang = list_masakan_daun_pisang
    
    def set_list_snack_daun_pisang(self, list_snack_daun_pisang):
        # Mengubah menu snack yang disajikan
        self._list_snack_daun_pisang = list_snack_daun_pisang