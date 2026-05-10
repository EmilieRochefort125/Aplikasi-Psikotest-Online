def hitung_k003(cursor, user_id, test_id=None):
    """
    Menghitung skor Gaya Belajar (K003).
    Output berupa hasil dominan (string) dan rincian skor dalam persentase.
    """
    if test_id:
        cursor.execute("""
            SELECT s.gaya, AVG(j.skala) as total
            FROM jawaban_user j
            JOIN soal s ON j.id_soal = s.id_soal
            WHERE j.id_user=%s 
            AND j.test_id=%s
            AND s.id_kategori='K003'
            GROUP BY s.gaya
        """, (user_id, test_id))
    else:
        cursor.execute("""
            SELECT s.gaya, AVG(j.skala) as total
            FROM jawaban_user j
            JOIN soal s ON j.id_soal = s.id_soal
            WHERE j.id_user=%s 
            AND s.id_kategori='K003'
            GROUP BY s.gaya
        """, (user_id,))

    data = cursor.fetchall()

    # Dictionary standar Skala Cima
    skor = {
        'Visual': 0.0,
        'Auditory': 0.0,
        'Kinesthetic': 0.0
    }

    # ==========================================
    # PROSES DATA & NORMALISASI
    # ==========================================
    for d in data:
        # Menghapus spasi dan menormalkan teks dari database
        gaya_db = str(d['gaya']).strip().lower()
        
        for key in skor.keys():
            if key.lower() == gaya_db:
                # Konversi AVG ke float dan ubah ke persentase (rata-rata / 5 * 100)
                rata_rata = float(d['total']) if d['total'] else 0.0
                skor[key] = round((rata_rata / 5) * 100, 2)

    # ==========================================
    # LOGIKA PENENTUAN HASIL (TIE-BREAKER)
    # ==========================================
    
    # 1. Cari nilai tertinggi
    skor_max = max(skor.values())

    # 2. Validasi jika user belum mengisi jawaban sama sekali
    if skor_max == 0:
        return "Belum Mengerjakan", skor

    # 3. Ambil semua gaya belajar yang memiliki skor tertinggi (untuk handle nilai seri)
    gaya_menang = [k for k, v in skor.items() if v == skor_max]

    # 4. Gabungkan hasil jika seri (Contoh: "Visual & Kinesthetic")
    hasil = " & ".join(gaya_menang)

    return hasil, skor