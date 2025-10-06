from DaunPisang import DaunPisang
from Individu import Individu
from PetaniDaunPisang import PetaniDaunPisang
from KaryawanPemrosesanDaunPisang import KaryawanPemrosesanDaunPisang
from EksportirDaunPisang import EksportirDaunPisang
from KategoriStandarEkspor import KategoriStandarEkspor
from NegaraEksporDaunPisang import NegaraEksporDaunPisang


def main():
    # Header program dengan formatting yang rapi
    print("=" * 60)
    print("SISTEM MANAJEMEN DAUN PISANG")
    print("=" * 60)
    
    # 1. Demonstrasi Array of Objects untuk DaunPisang
    # Membuat kumpulan objek daun pisang dengan berbagai jenis
    print("\n1. DATA DAUN PISANG")
    print("-" * 40)
    daun_pisang_list = [
        DaunPisang("DP001", "Daun Pisang Raja"),
        DaunPisang("DP002", "Daun Pisang Kepok"),
        DaunPisang("DP003", "Daun Pisang Ambon")
    ]
    
    # Loop untuk menampilkan data semua objek daun pisang
    for i, daun in enumerate(daun_pisang_list):
        print(f"Daun Pisang {i+1}:")
        print(f"  Kode: {daun.get_kode()}")      # Menggunakan getter method
        print(f"  Nama: {daun.get_nama()}")      # Menggunakan getter method
        print()
    
    # 2. Demonstrasi Array of Objects untuk Individu (base class)
    print("2. DATA INDIVIDU")
    print("-" * 40)
    individu_list = [
        Individu("3201234567890123", "Budi Santoso", "Jl. Merdeka No. 10, Bandung"),
        Individu("3201234567890124", "Siti Rahayu", "Jl. Sudirman No. 25, Jakarta")
    ]
    
    # Menampilkan data individu menggunakan getter methods
    for i, individu in enumerate(individu_list):
        print(f"Individu {i+1}:")
        print(f"  No KTP: {individu.get_no_ktp()}")
        print(f"  Nama: {individu.get_nama()}")
        print(f"  Alamat: {individu.get_alamat()}")
        print()
    
    # 3. Demonstrasi Inheritance dan Aggregation - PetaniDaunPisang
    print("3. DATA PETANI DAUN PISANG")
    print("-" * 40)
    petani_list = [
        # Setiap petani memiliki list daun pisang yang dibudidayakan (aggregation)
        PetaniDaunPisang("3201234567890125", "Ahmad Surya", "Jl. Tani Makmur No. 5, Bogor", [daun_pisang_list[0], daun_pisang_list[1]]),
        PetaniDaunPisang("3201234567890126", "Ibu Mariam", "Jl. Sawah Indah No. 12, Sukabumi", [daun_pisang_list[1], daun_pisang_list[2]]),
        PetaniDaunPisang("3201234567890127", "Pak Joko", "Jl. Kebun Raya No. 8, Cianjur", [daun_pisang_list[0], daun_pisang_list[2]])
    ]
    
    # Menampilkan data petani termasuk relasi agregasinya
    for i, petani in enumerate(petani_list):
        print(f"Petani {i+1}:")
        # Data dari parent class (Individu)
        print(f"  No KTP: {petani.get_no_ktp()}")
        print(f"  Nama: {petani.get_nama()}")
        print(f"  Alamat: {petani.get_alamat()}")
        # Data khusus petani (aggregation dengan DaunPisang)
        print(f"  Jenis Daun Pisang yang Dibudidayakan:")
        for daun in petani.get_list_daun_pisang():
            print(f"    - {daun.get_nama()} ({daun.get_kode()})")
        print()
    
    # 4. Demonstrasi Master Data - KategoriStandarEkspor
    print("4. DATA KATEGORI STANDAR EKSPOR")
    print("-" * 40)
    kategori_standar_list = [
        # Berbagai tingkatan standar ekspor dari premium hingga ekonomis
        KategoriStandarEkspor("KSE001", "Premium Export", "Sangat Tinggi", "Grade A", "Premium Packaging"),
        KategoriStandarEkspor("KSE002", "Standard Export", "Tinggi", "Grade B", "Standard Packaging"),
        KategoriStandarEkspor("KSE003", "Economic Export", "Sedang", "Grade C", "Basic Packaging")
    ]
    
    # Menampilkan detail setiap kategori standar ekspor
    for i, kategori in enumerate(kategori_standar_list):
        print(f"Kategori Standar {i+1}:")
        print(f"  Kode: {kategori.get_kode_standar()}")
        print(f"  Nama: {kategori.get_nama_standar()}")
        print(f"  Level Kebersihan: {kategori.get_level_kebersihan()}")
        print(f"  Kualitas Daun: {kategori.get_kualitas_daun()}")
        print(f"  Level Packaging: {kategori.get_level_packaging()}")
        print()
    
    # 5. Demonstrasi Aggregation - NegaraEksporDaunPisang
    print("5. DATA NEGARA EKSPOR DAUN PISANG")
    print("-" * 40)
    negara_ekspor_list = [
        # Setiap negara menerima standar ekspor tertentu (aggregation)
        NegaraEksporDaunPisang("NEG001", "Jepang", [kategori_standar_list[0], kategori_standar_list[1]]),
        NegaraEksporDaunPisang("NEG002", "Korea Selatan", [kategori_standar_list[0]]),
        NegaraEksporDaunPisang("NEG003", "Malaysia", [kategori_standar_list[1], kategori_standar_list[2]])
    ]
    
    # Menampilkan negara dan standar ekspor yang diterima
    for i, negara in enumerate(negara_ekspor_list):
        print(f"Negara Ekspor {i+1}:")
        print(f"  Kode: {negara.get_kode_negara()}")
        print(f"  Nama: {negara.get_nama()}")
        print(f"  Standar Ekspor yang Diterima:")
        # Menampilkan relasi agregasi dengan KategoriStandarEkspor
        for kategori in negara.get_list_kategori_standar_ekspor():
            print(f"    - {kategori.get_nama_standar()} ({kategori.get_kode_standar()})")
        print()
    
    # 6. Demonstrasi Inheritance dan Multiple Aggregation - KaryawanPemrosesanDaunPisang
    print("6. DATA KARYAWAN PEMROSESAN DAUN PISANG")
    print("-" * 40)
    karyawan_list = [
        # Karyawan dengan spesialisasi berbeda dan bekerja dengan petani tertentu
        KaryawanPemrosesanDaunPisang("3201234567890128", "Andi Wijaya", "Jl. Industri No. 15, Bandung", "Pembersihan", [petani_list[0], petani_list[1]]),
        KaryawanPemrosesanDaunPisang("3201234567890129", "Maya Sari", "Jl. Pabrik No. 20, Bogor", "Packaging", [petani_list[1], petani_list[2]]),
        KaryawanPemrosesanDaunPisang("3201234567890130", "Rudi Hartono", "Jl. Produksi No. 7, Sukabumi", "Quality Control", [petani_list[0], petani_list[2]])
    ]
    
    # Menampilkan data karyawan beserta relasinya dengan petani
    for i, karyawan in enumerate(karyawan_list):
        print(f"Karyawan {i+1}:")
        # Data dari parent class (Individu)
        print(f"  No KTP: {karyawan.get_no_ktp()}")
        print(f"  Nama: {karyawan.get_nama()}")
        print(f"  Alamat: {karyawan.get_alamat()}")
        # Data khusus karyawan
        print(f"  Jenis Pekerjaan: {karyawan.get_jenis()}")
        # Relasi agregasi dengan PetaniDaunPisang
        print(f"  Bekerja dengan Petani:")
        for petani in karyawan.get_list_petani_daun_pisang():
            print(f"    - {petani.get_nama()}")
        print()
    
    # 7. Membuat Array of Objects untuk EksportirDaunPisang
    print("7. DATA EKSPORTIR DAUN PISANG")
    print("-" * 40)
    eksportir_list = [
        # Eksportir mewarisi Individu, berelasi Aggregation dengan NegaraEksporDaunPisang dan PetaniDaunPisang
        EksportirDaunPisang("3201234567890131", "PT. Daun Pisang Nusantara", "Jl. Ekspor No. 100, Jakarta", True, [negara_ekspor_list[0], negara_ekspor_list[1]], [petani_list[0], petani_list[1]]),
        EksportirDaunPisang("3201234567890132", "CV. Global Banana Leaf", "Jl. International No. 50, Surabaya", False, [negara_ekspor_list[1], negara_ekspor_list[2]], [petani_list[1], petani_list[2]])
    ]
    
    for i, eksportir in enumerate(eksportir_list):
        print(f"Eksportir {i+1}:")
        print(f"  No KTP: {eksportir.get_no_ktp()}")
        print(f"  Nama: {eksportir.get_nama()}")
        print(f"  Alamat: {eksportir.get_alamat()}")
        print(f"  Status Jual Lokal: {'Ya' if eksportir.get_status_jual_lokal() else 'Tidak'}")
        print(f"  Negara Tujuan Ekspor:")
        for negara in eksportir.get_list_negara_ekspor_daun_pisang():
            print(f"    - {negara.get_nama()}")
        print(f"  Bekerja dengan Petani:")
        for petani in eksportir.get_list_petani_daun_pisang():
            print(f"    - {petani.get_nama()}")
        print()
    
    # Bagian 8, 9, 10 yang menggunakan MasakanDaunPisang, SnackDaunPisang, 
    # dan RestoranMakananDaunPisang telah dihapus.

if __name__ == "__main__":
    main()