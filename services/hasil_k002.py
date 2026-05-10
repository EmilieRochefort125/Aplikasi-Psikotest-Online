def hitung_k002(cursor, user_id, test_id=None):
    """
    Menghitung tipe kepribadian MBTI.
    Disesuaikan untuk menangani input dinamis dari fitur Inject Soal.
    """

    if test_id:
        cursor.execute("""
            SELECT j.jawaban, s.sub_kategori
            FROM jawaban_user j
            JOIN soal s ON j.id_soal = s.id_soal
            WHERE j.id_user=%s 
            AND j.test_id=%s
            AND s.id_kategori='K002'
        """, (user_id, test_id))
    else:
        cursor.execute("""
            SELECT j.jawaban, s.sub_kategori
            FROM jawaban_user j
            JOIN soal s ON j.id_soal = s.id_soal
            WHERE j.id_user=%s 
            AND s.id_kategori='K002'
        """, (user_id,))

    data = cursor.fetchall()

    # Pasangan dimensi MBTI
    pasangan = {
        'E': 'I', 'I': 'E',
        'S': 'N', 'N': 'S',
        'T': 'F', 'F': 'T',
        'J': 'P', 'P': 'J'
    }

    # Inisialisasi skor untuk setiap huruf
    skor = {k: 0 for k in pasangan.keys()}

    for row in data:
        # Normalisasi input sub_kategori (E, S, T, J) untuk mencegah error typo
        dim = str(row['sub_kategori']).strip().upper()

        if dim in skor:
            if row['jawaban'] == 'A':
                skor[dim] += 1
            else:
                # Jika jawaban B, maka poin diberikan ke pasangan dimensinya
                skor[pasangan[dim]] += 1

    # Konstruksi hasil 4 huruf berdasarkan skor tertinggi di setiap pasangan
    hasil = ''
    hasil += 'E' if skor['E'] >= skor['I'] else 'I'
    hasil += 'S' if skor['S'] >= skor['N'] else 'N'
    hasil += 'T' if skor['T'] >= skor['F'] else 'F'
    hasil += 'J' if skor['J'] >= skor['P'] else 'P'

    return hasil