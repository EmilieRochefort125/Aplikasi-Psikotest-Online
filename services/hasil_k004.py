def hitung_k004(cursor, id_user, test_id=None):
    """
    Menghitung skor Kesejahteraan Emosi (K004).
    Logika: 
    - Soal Positif: Skor tetap (1=1, 5=5)
    - Soal Negatif: Skor dibalik (1=5, 5=1)
    """

    if test_id:
        cursor.execute("""
            SELECT j.skala, s.tipe 
            FROM jawaban_user j
            JOIN soal s ON j.id_soal = s.id_soal
            WHERE j.id_user=%s 
            AND j.test_id=%s
            AND s.id_kategori='K004'
        """, (id_user, test_id))
    else:
        cursor.execute("""
            SELECT j.skala, s.tipe 
            FROM jawaban_user j
            JOIN soal s ON j.id_soal = s.id_soal
            WHERE j.id_user=%s AND s.id_kategori='K004'
        """, (id_user,))
    
    daftar_jawaban = cursor.fetchall()
    
    if not daftar_jawaban:
        return 0, 0 # Mengembalikan skor dan jumlah soal

    total_skor = 0
    jumlah_soal = len(daftar_jawaban) # Hitung jumlah soal secara dinamis

    for baris in daftar_jawaban:
        skala = int(baris['skala'])
        tipe = baris['tipe']
        
        if tipe == 'positif':
            total_skor += skala
        else:
            # Balik skor untuk soal negatif agar tetap sinkron
            total_skor += (6 - skala)
            
    return total_skor, jumlah_soal


def get_interpretasi_k004(total_skor, jumlah_soal):
    """
    Mengubah total skor menjadi kategori teks berdasarkan PERSENTASE.
    Berapapun jumlah soalnya, interpretasi tetap akurat.
    """
    if jumlah_soal == 0:
        return {"kategori": "-", "deskripsi": "-"}

    # Skor Maksimal = Jumlah Soal * 5
    skor_maksimal = jumlah_soal * 5
    persentase = (total_skor / skor_maksimal) * 100

    # Penentuan kategori berdasarkan rentang persentase
    if persentase >= 80: # Setara 100/125
        return {
            "kategori": "Sangat Baik (Prima)",
            "deskripsi": "Kondisi emosi Anda sangat stabil. Anda memiliki ketahanan mental yang kuat dalam menghadapi tantangan di sekolah."
        }
    elif persentase >= 60: # Setara 75/125
        return {
            "kategori": "Baik (Stabil)",
            "deskripsi": "Kondisi emosi Anda cenderung stabil. Tetap jaga keseimbangan antara waktu belajar dan istirahat agar tidak kelelahan."
        }
    elif persentase >= 40: # Setara 50/125
        return {
            "kategori": "Cukup (Perlu Relaksasi)",
            "deskripsi": "Anda mungkin sedang merasa sedikit tertekan. Cobalah untuk meluangkan waktu melakukan hobi atau bercerita dengan teman dekat."
        }
    else:
        return {
            "kategori": "Butuh Perhatian (Stres Tinggi)",
            "deskripsi": "Anda sedang mengalami tekanan emosional yang cukup berat. Sangat disarankan untuk beristirahat sejenak atau berkonsultasi dengan Guru BK untuk mendapatkan dukungan."
        }