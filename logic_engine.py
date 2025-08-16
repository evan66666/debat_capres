import random

def pilih_topik():
    topik_capres = [
        # Perekonomian
        "Strategi mengatasi pengangguran di Indonesia",
        "Kebijakan harga kebutuhan pokok agar stabil",
        "Mendorong industrialisasi dan hilirisasi SDA",

        # Pendidikan
        "Pemerataan akses pendidikan berkualitas di seluruh Indonesia",
        "Reformasi kurikulum untuk menghadapi era digital",
        "Peningkatan gaji dan kesejahteraan guru",

        # Kesehatan
        "Perbaikan layanan BPJS dan akses kesehatan",
        "Penanganan stunting secara nasional",
        "Fasilitas kesehatan untuk daerah terpencil",

        # Hukum dan HAM
        "Reformasi hukum dan peradilan yang independen",
        "Penegakan HAM di Papua",
        "Strategi pemberantasan korupsi yang efektif",

        # Pertahanan dan keamanan
        "Modernisasi alutsista TNI",
        "Menghadapi ancaman serangan siber",
        "Peran diplomasi ekonomi di ASEAN",

        # Lingkungan dan energi
        "Transisi energi terbarukan di Indonesia",
        "Penanggulangan banjir dan krisis iklim",
        "Pengelolaan tambang yang berkelanjutan",

        # Infrastruktur
        "Proyek Ibu Kota Negara (IKN) dan dampaknya",
        "Pembangunan transportasi publik yang merata",
        "Akses internet di seluruh wilayah Indonesia",

        # Pemerintahan dan birokrasi
        "Efisiensi anggaran negara untuk program prioritas",
        "Digitalisasi pelayanan publik",
        "Reformasi birokrasi untuk menghilangkan KKN"
    ]
    return random.choice(topik_capres)
