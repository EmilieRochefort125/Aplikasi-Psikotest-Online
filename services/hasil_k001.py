def hitung_k001(cursor, user_id, test_id):
    """
    Menghitung rata-rata skor per sub kategori K001 (Multiple Intelligence).
    Output dikonversi ke persentase (0-100%) agar sinkron dengan Chart Radar.
    """
    cursor.execute("""
        SELECT j.skala, s.sub_kategori
        FROM jawaban_user j
        JOIN soal s ON j.id_soal = s.id_soal
        WHERE j.id_user=%s 
        AND j.test_id=%s
        AND s.id_kategori='K001'
    """, (user_id, test_id))

    data = cursor.fetchall()
    
    # Inisialisasi kategori sesuai standar Skala Cima
    skor = {
        "linguistik": 0, "logika_matematika": 0, "visual_spasial": 0,
        "kinestetik": 0, "musikal": 0, "interpersonal": 0,
        "intrapersonal": 0, "naturalis": 0
    }
    jumlah = {k: 0 for k in skor}

    for d in data:
        # Gunakan .lower() dan .strip() untuk menghindari error akibat typo saat Inject Soal
        sub = str(d['sub_kategori']).lower().strip()
        
        if sub in skor:
            skor[sub] += d['skala']
            jumlah[sub] += 1

    # Finalisasi skor ke format persentase
    for k in skor:
        if jumlah[k] > 0:
            # Rumus: (Total Skor / (Jumlah Soal * Skor Maksimal 5)) * 100
            rata_rata = skor[k] / jumlah[k]
            skor[k] = round((rata_rata / 5) * 100, 2)
        else:
            skor[k] = 0

    return skor