from flask import Flask, render_template, request, redirect, url_for, flash, session
from functools import wraps
from db import get_connection, catat_log
from werkzeug.security import generate_password_hash, check_password_hash
from services.hasil_k001 import hitung_k001
from services.hasil_k002 import hitung_k002
from services.hasil_k003 import hitung_k003
from services.hasil_k004 import hitung_k004, get_interpretasi_k004
from flask_mail import Mail, Message
import random
import time
import uuid
import string


app = Flask(__name__)
app.secret_key = 'secret123'

# ============================================================
# KONFIGURASI BANK SOAL
# Jumlah soal yang DITAMPILKAN ke siswa dari total bank soal.
# Jika bank soal < limit, semua soal di bank akan digunakan.
# ============================================================
SOAL_LIMIT = {
    'K001': 24,   # Kecerdasan Majemuk  (bank bisa 64+)
    'K002': 32,   # Kepribadian MBTI    (bank bisa 80+)
    'K003': 15,   # Gaya Belajar        (bank bisa 30+)
    'K004': 20,   # Kesejahteraan Emosi (bank bisa 40+)
}


# =========================
# HELPER
# =========================
def is_login():
    return session.get('logged_in') == True

def safe_redirect_login():
    return redirect(url_for('login'))


# Decorator untuk mengunci halaman khusus Admin
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Cek apakah user sudah login dan apakah rolenya admin
        if not session.get('user_id') or session.get('role') != 'admin':
            flash("Akses ditolak! Anda harus login sebagai admin.", "danger")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Decorator untuk mengunci halaman khusus Siswa
def student_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('user_id') or session.get('role') != 'siswa':
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# =========================
# HOME
# =========================
@app.route('/')
def home():
    if is_login():
        if session.get('role') == 'admin':
            return redirect(url_for('admin_dashboard'))
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


# =========================
# LOGIN 
# =========================
@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Fungsi Login Terpusat SMKN 2 Cimahi.
    Menggunakan NIS sebagai username dan password default.
    """
    
    # 1. Cek jika user sudah login sebelumnya (Auto-redirect)
    if session.get('logged_in'):
        if session.get('role') == 'admin':
            return redirect(url_for('admin_dashboard'))
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        nis_input = request.form.get('nis')
        password_input = request.form.get('password')

        # Validasi input kosong agar sistem tidak memproses data sia-sia
        if not nis_input or not password_input:
            flash("NIS dan kata sandi wajib diisi.", "danger")
            return render_template('login.html')

        connection = get_connection()
        try:
            with connection.cursor() as cursor:
                # Cari user berdasarkan NIS sesuai revisi database SMKN 2 Cimahi[cite: 19]
                sql = "SELECT * FROM users WHERE nis = %s"
                cursor.execute(sql, (nis_input,))
                user = cursor.fetchone()

            if user:
                # 2. Verifikasi Password
                # Mendukung pengecekan hash atau password yang sama dengan NIS (login pertama kali)
                # Password default siswa diatur sama dengan NIS untuk kemudahan akses[cite: 19]
                if check_password_hash(user['password'], password_input) or password_input == str(user['nis']):
                    
                    # Bersihkan session lama untuk keamanan[cite: 3]
                    session.clear()
                    
                    # Simpan data penting ke dalam Session[cite: 3, 4]
                    session['logged_in'] = True
                    session['user_id'] = user['id']
                    session['nama'] = user['nama']
                    session['nis'] = user['nis'] 
                    session['role'] = user['role']  # Penting untuk decorator @admin_required[cite: 3]
                    session['jurusan'] = user.get('jurusan', 'UMUM')

                    flash(f"Selamat datang, {user['nama']}!", "success")
                    
                    # 3. Pengalihan Route Berdasarkan Role (Tanpa Super Admin)[cite: 3]
                    if user['role'] == 'admin':
                        return redirect(url_for('admin_dashboard'))
                    else:
                        return redirect(url_for('dashboard'))
                else:
                    flash("Kata sandi salah. Silakan coba lagi.", "danger")
            else:
                flash("Nomor NIS tidak terdaftar di sistem.", "danger")
                
        except Exception as e:
            print(f"🔥 LOGIN ERROR: {e}")
            flash("Terjadi kesalahan pada sistem. Hubungi Admin.", "danger")
        finally:
            connection.close()

    return render_template('login.html')

# =========================
# ADMIN: KELOLA SOAL (CRUD)
# =========================

@app.route('/admin/soal')
@admin_required # Mengunci akses secara permanen hanya untuk role admin
def daftar_soal():
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # 1. Ambil semua soal dan urutkan berdasarkan kategori
        # Urutan ASC memastikan tampilan per jenis tes (K001, K002, dst) tersusun rapi.
        cursor.execute("SELECT * FROM soal ORDER BY id_kategori ASC, id_soal ASC")
        raw_soal = cursor.fetchall()
        
        # 2. Konversi ke Dictionary secara dinamis[cite: 12]
        # Berguna jika connector database kamu mengembalikan data dalam format Tuple.
        data_soal = []
        if raw_soal:
            for s in raw_soal:
                if not isinstance(s, dict):
                    cols = [desc[0] for desc in cursor.description]
                    data_soal.append(dict(zip(cols, s)))
                else:
                    data_soal.append(s)
                
    except Exception as e:
        print(f"🔥 Error Kelola Soal: {e}")
        data_soal = []
    finally:
        conn.close()
    
    # 3. Render ke folder admin[cite: 12]
    # Pastikan file soal.html berada di folder yang tepat agar tidak terjadi TemplateNotFound.
    return render_template('admin/soal.html', soal=data_soal)

@app.route('/admin/tambah_soal', methods=['POST'])
@admin_required  # Proteksi akses otomatis khusus role admin
def tambah_soal():
    # 1. Menangkap data utama dari form
    id_kategori = request.form.get('id_kategori')
    pertanyaan = request.form.get('pertanyaan')
    
    # 2. Menangkap data pendukung berdasarkan kategori (PENTING untuk akurasi Chart)
    # sub_kategori digunakan untuk K001 dan K002 (MBTI)
    sub_kategori = request.form.get('sub_kategori') or request.form.get('sub_kategori_mbti')
    # gaya digunakan khusus untuk K003
    gaya = request.form.get('gaya')
    # tipe (positif/negatif) digunakan khusus untuk K004
    tipe = request.form.get('tipe')
    
    # Opsi jawaban khusus MBTI
    opsi_a = request.form.get('opsi_a')
    opsi_b = request.form.get('opsi_b')

    conn = get_connection()
    cursor = conn.cursor()
    try:
        # 3. Masukkan data ke database secara lengkap sesuai struktur revisi
        # Generate id_soal unik karena kolom bukan AUTO_INCREMENT (tipe VARCHAR)
        # Pakai UUID pendek agar tidak tabrakan dengan ID existing (E401, dst)
        next_id = 'S' + str(uuid.uuid4())[:7].upper().replace('-', '')

        cursor.execute("""
            INSERT INTO soal (id_soal, id_kategori, pertanyaan, sub_kategori, gaya, tipe, opsi_a, opsi_b)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (next_id, id_kategori, pertanyaan, sub_kategori, gaya, tipe, opsi_a, opsi_b))
        
        conn.commit()
        
        # 4. Catat aktivitas ke log sistem
        catat_log(
            nama_user=session.get('nama'),
            role_user=session.get('role'),
            aksi="INJECT SOAL",
            detail=f"Menambahkan soal baru ke kategori {id_kategori}"
        )
        
        flash("Soal berhasil disuntikkan ke database Skala Cima!", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Gagal Inject Soal: {e}", "danger")
        print(f"🔥 ERROR INJECT: {e}")
    finally:
        conn.close()
        
    return redirect(url_for('daftar_soal'))


# =========================
# DASHBOARD 
# =========================

@app.route('/dashboard')
def dashboard():
    # 1. Cek Login Dasar
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    # 2. Proteksi Role
    if session.get('role') == 'admin':
        return redirect(url_for('admin_dashboard'))

    # 3. Ambil data dari session (BERSIH DARI TULISAN CITE)
    user_id = session.get('user_id')
    
    user_data = {
        'id': user_id,
        'nama': session.get('nama'),
        'nis': session.get('nis'),
        'jurusan': session.get('jurusan')
    }

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # 4. Ambil Riwayat Hasil Tes
        cursor.execute("""
            SELECT id_hasil, id_kategori, hasil_kategori, tanggal
            FROM hasil
            WHERE id_user = %s
            ORDER BY tanggal DESC
        """, (user_id,))

        raw_history = cursor.fetchall()
        history = []
        if raw_history:
            for h in raw_history:
                if not isinstance(h, dict):
                    cols = [desc[0] for desc in cursor.description]
                    history.append(dict(zip(cols, h)))
                else:
                    history.append(h)

    except Exception as e:
        print(f"🔥 ERROR DASHBOARD SISWA: {e}")
        history = []
    finally:
        conn.close()

    return render_template('dashboard.html', user=user_data, history=history)

# =====================
# LIHAT HASIL
# ======================

@app.route('/lihat_hasil/<int:id_hasil>')
def lihat_hasil(id_hasil):
    if not is_login():
        return redirect(url_for('login'))

    conn = get_connection()
    cursor = conn.cursor()

    # Logika Gabungan: Admin bisa lihat semua, Siswa hanya miliknya
    if session.get('role') == 'admin':
        cursor.execute("SELECT * FROM hasil WHERE id_hasil = %s", (id_hasil,))
    else:
        cursor.execute("SELECT * FROM hasil WHERE id_hasil = %s AND id_user = %s", 
                       (id_hasil, session.get('user_id')))

    data = cursor.fetchone()
    
    if not data:
        conn.close()
        flash("Data hasil tidak ditemukan atau Anda tidak memiliki akses.", "danger")
        return redirect(url_for('dashboard'))

    # Ambil info dasar dari database
    test_id = data['test_id']
    id_user_pemilik = data['id_user']
    kategori = data['id_kategori']
    tanggal = data['tanggal']
    hasil_db = data['hasil_kategori']
    
    # Inisialisasi variabel untuk template
    pemenang_list = []
    labels = []
    values = []
    skor_grafik = {}
    skor_emosi = 0
    jumlah_soal = 0

    # ==========================================
    # LOGIKA HITUNG ULANG UNTUK TAMPILAN LENGKAP
    # ==========================================
    if kategori == 'K001':
        skor_grafik = hitung_k001(cursor, id_user_pemilik, test_id)
        total = sum(skor_grafik.values()) or 1
        persen = {k: round((v / total) * 100) for k, v in skor_grafik.items()}
        urut_skor = sorted(persen.items(), key=lambda x: x[1], reverse=True)
        
        # Mapping Nama (Logika mtk dihapus jadi Logika saja sesuai request)
        rekomendasi_map = {
            'linguistik': {
                'nama': 'Linguistik',
                'desk': 'Kamu memiliki kecerdasan linguistik yang dominan — kemampuan luar biasa dalam memahami, mengolah, dan mengekspresikan bahasa secara lisan maupun tulisan. Kamu cenderung mudah memahami teks yang kompleks, senang bercerita, berdebat, atau menulis. Jalur karir yang sangat cocok untukmu antara lain jurnalis, penulis konten, guru bahasa, pengacara, penyiar, atau copywriter. Dalam belajar, kamu paling efektif melalui membaca, menulis catatan, berdiskusi, dan mendengarkan penjelasan verbal yang detail.'
            },
            'logika_matematika': {
                'nama': 'Logika',
                'desk': 'Kamu unggul dalam kecerdasan logika-matematika — kemampuan berpikir sistematis, analitis, dan terstruktur. Kamu menyukai tantangan yang membutuhkan penalaran sebab-akibat, pola angka, atau pemecahan masalah bertahap. Profesi yang sangat sesuai meliputi programmer, analis data, insinyur, akuntan, ilmuwan, atau peneliti. Gaya belajarmu paling optimal saat materi disajikan secara terstruktur dengan langkah-langkah yang jelas, contoh kasus nyata, serta eksperimen atau perhitungan yang bisa kamu uji sendiri.'
            },
            'spasial': {
                'nama': 'Visual Spasial',
                'desk': 'Kamu memiliki kecerdasan visual-spasial yang kuat — kemampuan membayangkan, menginterpretasi, dan memanipulasi objek dalam ruang secara mental. Kamu mudah memahami peta, diagram, dan desain, serta punya selera estetika yang tajam. Karir yang sangat cocok untukmu antara lain arsitek, desainer grafis, animator, fotografer, ilustrator, atau insinyur sipil. Belajar paling efektif dengan bantuan visual seperti infografis, video, mind map, diagram, dan warna-warna yang membantu mengorganisir informasi.'
            },
            'visual_spasial': {
                'nama': 'Visual Spasial',
                'desk': 'Kamu memiliki kecerdasan visual-spasial yang kuat — kemampuan membayangkan, menginterpretasi, dan memanipulasi objek dalam ruang secara mental. Kamu mudah memahami peta, diagram, dan desain, serta punya selera estetika yang tajam. Karir yang sangat cocok untukmu antara lain arsitek, desainer grafis, animator, fotografer, ilustrator, atau insinyur sipil. Belajar paling efektif dengan bantuan visual seperti infografis, video, mind map, diagram, dan warna-warna yang membantu mengorganisir informasi.'
            },
            'kinestetik': {
                'nama': 'Kinestetik',
                'desk': 'Kamu memiliki kecerdasan kinestetik yang menonjol — kemampuan belajar dan memahami sesuatu melalui gerakan tubuh, sentuhan, dan pengalaman langsung. Kamu lebih mudah menyerap informasi ketika terlibat aktif secara fisik, bukan hanya duduk mendengarkan. Bidang yang sangat sesuai untukmu antara lain atlet, penari, teknisi, dokter bedah, pelatih olahraga, atau pengrajin. Dalam belajar, kamu akan lebih cepat paham melalui praktik langsung, simulasi, demonstrasi, dan kegiatan berbasis gerak atau eksperimen nyata.'
            },
            'musikal': {
                'nama': 'Musikal',
                'desk': 'Kamu memiliki kecerdasan musikal yang tinggi — kepekaan alami terhadap nada, ritme, melodi, dan pola suara. Kamu mungkin mudah mengingat lagu, peka terhadap suara di sekitar, atau merasa lebih fokus saat belajar dengan musik tertentu. Jalur karir yang sangat cocok antara lain musisi, komposer, produser musik, terapis musik, guru seni, atau sound designer. Metode belajar yang efektif bagimu meliputi menghafal dengan ritme atau lagu, belajar sambil mendengarkan musik instrumental, serta mengubah materi menjadi sajak atau jingle yang mudah diingat.'
            },
            'interpersonal': {
                'nama': 'Interpersonal',
                'desk': 'Kamu memiliki kecerdasan interpersonal yang dominan — kemampuan luar biasa dalam memahami perasaan, motivasi, dan kebutuhan orang lain. Kamu biasanya mudah bergaul, pandai berempati, dan sering menjadi tempat curhat atau pemimpin alami dalam kelompok. Profesi yang sangat sesuai untukmu antara lain konselor, psikolog, guru, manajer tim, wirausahawan sosial, diplomat, atau pekerja sosial. Kamu belajar paling efektif dalam lingkungan kolaboratif — diskusi kelompok, proyek tim, dan interaksi langsung dengan orang lain sangat membantu pemahamanmu.'
            },
            'intrapersonal': {
                'nama': 'Intrapersonal',
                'desk': 'Kamu memiliki kecerdasan intrapersonal yang kuat — kemampuan mendalam untuk memahami diri sendiri: emosi, nilai, tujuan hidup, kelebihan, dan keterbatasanmu. Kamu cenderung reflektif, mandiri dalam berpikir, dan punya motivasi internal yang tinggi. Karir yang sangat cocok antara lain psikolog, filsuf, penulis, peneliti mandiri, konsultan karir, atau entrepreneur. Gaya belajarmu paling efektif saat kamu diberi ruang untuk refleksi diri — jurnal pribadi, belajar mandiri, menetapkan target sendiri, dan menghubungkan materi dengan pengalaman atau nilai-nilai pribadimu.'
            },
            'naturalis': {
                'nama': 'Naturalis',
                'desk': 'Kamu memiliki kecerdasan naturalis yang menonjol — kemampuan istimewa dalam mengamati, mengenali, dan memahami pola di alam: tumbuhan, hewan, cuaca, ekosistem, hingga fenomena lingkungan. Kamu cenderung tertarik pada kegiatan di luar ruangan dan peka terhadap perubahan di lingkungan sekitar. Jalur karir yang sangat sesuai antara lain ahli biologi, dokter hewan, ahli lingkungan, petani modern, peneliti ekologi, atau chef yang peka terhadap bahan alami. Belajar paling efektif saat dikaitkan dengan alam nyata — observasi lapangan, klasifikasi, eksperimen alam, dan studi kasus lingkungan.'
            },
        }

        labels = list(persen.keys())
        values = list(persen.values())
        for i in range(min(2, len(urut_skor))):
            key, val = urut_skor[i]
            det = rekomendasi_map.get(key, {'nama': key, 'desk': ''})
            pemenang_list.append({'nama': det['nama'], 'desk': det['desk']})

    elif kategori == 'K002':
        # UNTUK MBTI: Langsung kirim kode tipe (misal: ENTP) ke template. 
        # Deskripsi sudah ada di dalam file hasil_mbti.html
        conn.close()
        return render_template('hasil_mbti.html', 
                             hasil=hasil_db, 
                             tanggal=tanggal,
                             kategori_nama="Hasil Analisis Psikotest")

    elif kategori == 'K003':
        _, skor_grafik = hitung_k003(cursor, id_user_pemilik, test_id) 
        urut_skor = sorted(skor_grafik.items(), key=lambda x: x[1], reverse=True)
        
        saran_map = {
            'Visual': 'Gunakan diagram, warna, dan peta konsep saat belajar.',
            'Auditory': 'Dengarkan penjelasan lisan atau diskusi kelompok.',
            'Kinesthetic': 'Lakukan praktik langsung atau simulasi gerak tubuh.'
        }

        # Hanya ambil 3 kategori utama sesuai permintaan
        for i in range(min(2, len(urut_skor))):
            key, val = urut_skor[i]
            if key in saran_map:
                pemenang_list.append({'nama': key, 'desk': saran_map.get(key, '')})

    elif kategori == 'K004':
        skor_emosi, jumlah_soal = hitung_k004(cursor, id_user_pemilik, test_id)
        # Import fungsi interpretasi jika berada di file yang sama atau berbeda
        interpretasi = get_interpretasi_k004(skor_emosi, jumlah_soal)
        pemenang_list = [{'nama': interpretasi['kategori'], 'desk': interpretasi['deskripsi']}]

    conn.close()

    # Mapping Template
    templates = {
        'K001': 'hasil.html',
        'K003': 'hasil_gaya.html',
        'K004': 'hasil_emosi.html'
    }

    return render_template(
        templates.get(kategori),
        pemenang_list=pemenang_list,
        skor=skor_emosi if kategori == 'K004' else skor_grafik,
        labels=labels,
        values=values,
        jumlah_soal=jumlah_soal,
        tanggal=tanggal,
        kategori=kategori,
        kategori_nama="Hasil Analisis Psikotest"
    )
    
# =========================
# KOSONGKAN MASTER DATA (HAPUS SEMUA SISWA)
# =========================
@app.route('/admin/hapus_semua_siswa', methods=['POST'])
@admin_required
def hapus_semua_siswa():
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # 1. Hapus semua riwayat jawaban yang berelasi dengan akun 'siswa'
        cursor.execute("""
            DELETE FROM jawaban_user 
            WHERE id_user IN (SELECT id FROM users WHERE role = 'siswa')
        """)
        
        # 2. Hapus semua hasil tes yang berelasi dengan akun 'siswa'
        cursor.execute("""
            DELETE FROM hasil 
            WHERE id_user IN (SELECT id FROM users WHERE role = 'siswa')
        """)
        
        # 3. Terakhir, hapus semua akun utama yang memiliki role 'siswa'
        cursor.execute("DELETE FROM users WHERE role = 'siswa'")
        
        conn.commit()
        
        # Catat ke log aktivitas Admin
        catat_log(
            nama_user=session.get('nama'), 
            role_user=session.get('role'), 
            aksi="KOSONGKAN MASTER DATA", 
            detail="Menghapus SEMUA data siswa beserta hasil tesnya secara massal."
        )
        flash("Seluruh data siswa dan hasil tes berhasil dibersihkan!", "success")
        
    except Exception as e:
        conn.rollback() # Batalkan jika ada error
        flash(f"Gagal mengosongkan data: {e}", "danger")
        print(f"🔥 ERROR KOSONGKAN DATA: {e}")
    finally:
        conn.close()
        
    return redirect(url_for('data_siswa'))

# =========================
# ADMIN: TAMBAH SISWA BARU
# =========================
@app.route('/admin/tambah_siswa', methods=['GET', 'POST'])
@admin_required
def tambah_siswa():
    if request.method == 'POST':
        nama = request.form.get('nama')
        nis = request.form.get('nis')
        email = None  # email tidak digunakan
        jurusan = request.form.get('jurusan')
        kelas = request.form.get('kelas')
        gender = request.form.get('jk') # Sesuai database, nanti masuk ke kolom 'gender'
        
        if not nama or not nis:
            flash("Nama dan NIS wajib diisi!", "warning")
            return redirect(url_for('tambah_siswa'))

        # Password default disamakan dengan NIS, lalu di-hash biar aman
        password_default = generate_password_hash(nis)
        # Generate ID unik 8 karakter untuk user
        id_user = str(uuid.uuid4())[:8] 

        conn = get_connection()
        cursor = conn.cursor()
        try:
            # Masukkan data ke database dengan role otomatis 'siswa'
            cursor.execute("""
                INSERT INTO users (id, nis, nama, email, password, gender, role, jurusan, kelas, sekolah, login_type)
                VALUES (%s, %s, %s, %s, %s, %s, 'siswa', %s, %s, 'SMKN 2 Cimahi', 'manual')
            """, (id_user, nis, nama, email, password_default, gender, jurusan, kelas))
            
            conn.commit()
            
            catat_log(
                nama_user=session.get('nama'), 
                role_user=session.get('role'), 
                aksi="TAMBAH SISWA", 
                detail=f"Menambahkan siswa baru: {nama} (NIS: {nis})"
            )
            
            flash(f"Siswa {nama} berhasil ditambahkan! Password default adalah NIS-nya.", "success")
            return redirect(url_for('data_siswa'))
            
        except Exception as e:
            conn.rollback()
            if "Duplicate entry" in str(e):
                flash("Gagal: NIS atau Email tersebut sudah terdaftar di sistem!", "danger")
            else:
                flash(f"Gagal menambahkan siswa: {e}", "danger")
            print(f"🔥 ERROR TAMBAH SISWA: {e}")
        finally:
            conn.close()

    return render_template('tambah_siswa.html')

# =========================
# MULAI TES
# =========================
@app.route('/mulai/<kategori>')
def mulai(kategori):
    if not is_login():
        return safe_redirect_login()

    valid_kategori = ['K001', 'K002', 'K003', 'K004']
    if kategori not in valid_kategori:
        flash("Kategori tidak valid.", "danger")
        return redirect(url_for('dashboard'))

    conn = get_connection()
    cursor = conn.cursor()

    # ─── BANK SOAL: Ambil SEMUA soal di bank, lalu acak & batasi ────────────
    cursor.execute("SELECT id_soal FROM soal WHERE id_kategori=%s", (kategori,))
    data = cursor.fetchall()

    if not data:
        flash(f"Belum ada soal untuk kategori {kategori}", "warning")
        conn.close()
        return redirect(url_for('dashboard'))

    # Normalisasi ke list id_soal
    if data and isinstance(data[0], dict):
        semua_id = [d['id_soal'] for d in data]
    else:
        semua_id = [d[0] if isinstance(d, tuple) else d['id_soal'] for d in data]

    # Acak bank soal lalu ambil sejumlah SOAL_LIMIT per kategori
    limit = SOAL_LIMIT.get(kategori, len(semua_id))
    random.shuffle(semua_id)
    soal_dipilih = semua_id[:limit]   # Jika bank < limit, ambil semua yang ada
    # ─────────────────────────────────────────────────────────────────────────

    # Buat sesi ujian baru
    session['test_id'] = str(uuid.uuid4())
    session['soal_list'] = soal_dipilih

    session['index'] = 0
    session['kategori'] = kategori
    session['timer'] = int(time.time()) + (10 * 60)

    # PERBAIKAN PENTING: Gunakan user_id yang benar dan HANYA hapus jawaban di kategori ini
    user_id = session.get('user_id')
    
    cursor.execute("""
        DELETE FROM jawaban_user 
        WHERE id_user=%s AND id_soal IN (
            SELECT id_soal FROM soal WHERE id_kategori=%s
        )
    """, (user_id, kategori))

    conn.commit()
    conn.close()

    return redirect('/soal')

#admin
@app.route('/delete_hasil/<int:id>', methods=['POST'])
@admin_required
def delete_hasil(id):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM hasil WHERE id_hasil = %s", (id,))
        conn.commit()
        flash("Data berhasil dihapus!", "success")
    except Exception as e:
        flash(f"Gagal menghapus data: {str(e)}", "danger")
    finally:
        conn.close()
        
    return redirect(url_for('admin_dashboard'))


@app.route('/simpan_hasil')
def simpan_hasil():
    if not is_login(): return redirect('/login')

    kategori = session.get('kategori')
    user_id  = session.get('user_id')
    test_id  = session.get('test_id')

    # Validasi session — jika salah satu kosong, jangan lanjut
    if not kategori or not user_id or not test_id:
        flash("Sesi tes tidak valid. Silakan ulangi tes.", "danger")
        return redirect('/dashboard')

    conn   = get_connection()
    cursor = conn.cursor()

    hasil_akhir = ""
    try:
        # Hitung hasil sesuai kategori
        if kategori == 'K001':
            skor = hitung_k001(cursor, user_id, test_id)
            hasil_akhir = max(skor, key=skor.get) if skor else "-"

        elif kategori == 'K002':
            hasil_akhir = hitung_k002(cursor, user_id, test_id)

        elif kategori == 'K003':
            hasil_akhir, _ = hitung_k003(cursor, user_id, test_id)

        elif kategori == 'K004':
            skor_e, j_soal = hitung_k004(cursor, user_id, test_id)
            inter = get_interpretasi_k004(skor_e, j_soal)
            hasil_akhir = inter['kategori']

        # Simpan ke tabel hasil
        cursor.execute("""
            INSERT INTO hasil (id_user, test_id, id_kategori, hasil_kategori, tanggal)
            VALUES (%s, %s, %s, %s, NOW())
        """, (user_id, test_id, kategori, hasil_akhir))
        conn.commit()

    except Exception as e:
        conn.rollback()
        print(f"🔥 ERROR SIMPAN HASIL: {e}")
        flash("Terjadi kesalahan saat menyimpan hasil tes.", "danger")
        return redirect('/dashboard')
    finally:
        conn.close()

    return redirect('/hasil')

# =========================
# SOAL
# =========================
@app.route('/soal', methods=['GET', 'POST'])
def soal():
    if not is_login():
        return safe_redirect_login()

    soal_list = session.get('soal_list', [])
    index = session.get('index', 0)
    kategori = session.get('kategori')
    test_id = session.get('test_id')
    user_id = session.get('user_id')

    # Validasi sesi
    if not soal_list or not test_id or not user_id:
        flash("Sesi tes tidak valid.", "danger")
        return redirect('/dashboard')

    # Logika Timer
    waktu_akhir = session.get('timer', 0)
    sisa_detik = int(waktu_akhir - time.time()) if waktu_akhir else 60

    if waktu_akhir != 0 and time.time() > waktu_akhir:
        flash("Waktu tes telah habis!", "warning")
        return redirect(url_for('proses_simpan_akhir'))

    # Cek jika soal sudah habis lewat metode GET
    if index >= len(soal_list):
        return redirect(url_for('proses_simpan_akhir'))

    id_soal = soal_list[index]
    conn = get_connection()
    cursor = conn.cursor() 

    # =========================
    # POST (SIMPAN JAWABAN)
    # =========================
    if request.method == 'POST':
        if kategori == 'K002':
            jawaban = request.form.get('jawaban')
            if jawaban:
                cursor.execute("""
                    INSERT INTO jawaban_user (id_user, id_soal, jawaban, test_id) 
                    VALUES (%s,%s,%s,%s)
                """, (user_id, id_soal, jawaban, test_id))
        else:
            skala = request.form.get('skala')
            if skala:
                cursor.execute("""
                    INSERT INTO jawaban_user (id_user, id_soal, skala, test_id) 
                    VALUES (%s,%s,%s,%s)
                """, (user_id, id_soal, int(skala), test_id))

        conn.commit()
        conn.close()

        # Update Index
        new_index = index + 1
        session['index'] = new_index

        # PERBAIKAN: Jika soal terakhir sudah dijawab, langsung ke rute simpan
        if new_index >= len(soal_list):
            return redirect(url_for('proses_simpan_akhir'))
            
        return redirect('/soal')

    # =========================
    # GET (TAMPILKAN SOAL)
    # =========================
    cursor.execute("SELECT * FROM soal WHERE id_soal=%s", (id_soal,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return redirect('/dashboard')

    soal_data = {
        'pertanyaan': row['pertanyaan'],
        'opsi_a': row['opsi_a'],
        'opsi_b': row['opsi_b']
    }

    return render_template(
        'soal.html',
        data=soal_data,
        no=index + 1,
        total=len(soal_list),
        waktu_sisa=sisa_detik,
        kategori=kategori
    )

# ==========================================
# RUTE BARU: PROSES SIMPAN AKHIR KE DATABASE
# ==========================================
@app.route('/proses_simpan_akhir')
def proses_simpan_akhir():
    if not is_login(): return redirect('/login')
    
    user_id = session.get('user_id')
    test_id = session.get('test_id')
    kategori = session.get('kategori')
    
    conn = get_connection()
    cursor = conn.cursor()
    
    hasil_final = ""
    
    # Hitung skor berdasarkan kategori
    if kategori == 'K001':
        skor = hitung_k001(cursor, user_id, test_id)
        hasil_final = max(skor, key=skor.get) if skor else "-"
    elif kategori == 'K002':
        hasil_final = hitung_k002(cursor, user_id, test_id) # Pastikan fungsi ini return kode MBTI
    elif kategori == 'K003':
        hasil_final, _ = hitung_k003(cursor, user_id, test_id)
    elif kategori == 'K004':
        skor_e, j_soal = hitung_k004(cursor, user_id, test_id)
        inter = get_interpretasi_k004(skor_e, j_soal)
        hasil_final = inter['kategori']

    # SIMPAN KE TABEL HASIL AGAR MUNCUL DI HISTORY
    try:
        cursor.execute("""
            INSERT INTO hasil (id_user, test_id, id_kategori, hasil_kategori, tanggal)
            VALUES (%s, %s, %s, %s, NOW())
        """, (user_id, test_id, kategori, hasil_final))
        conn.commit()
    except Exception as e:
        print(f"🔥 Gagal Simpan Hasil: {e}")
    finally:
        conn.close()
        
    return redirect('/hasil')

# =========================
# BATAL TES
# =========================
@app.route('/batal_test')
def batal_test():
    if not is_login():
        return redirect('/login')

    conn = get_connection()
    cursor = conn.cursor()

    test_id = session.get('test_id')

    cursor.execute("""
        DELETE FROM jawaban_user 
        WHERE id_user=%s AND test_id=%s
    """, (session.get('user_id'), test_id))

    conn.commit()
    conn.close()

    # reset session
    session.pop('soal_list', None)
    session.pop('index', None)
    session.pop('kategori', None)
    session.pop('timer', None)
    session.pop('test_id', None)

    flash("Tes dibatalkan", "info")
    return redirect('/dashboard')


# ==========================================
# HASIL 
# ==========================================
@app.route('/hasil')
def hasil():
    # 1. Validasi Login
    if not is_login():
        return redirect(url_for('login'))

    # 2. Ambil data session
    kategori = session.get('kategori')
    test_id = session.get('test_id')
    user_id = session.get('user_id')

    # Jika session hilang, arahkan ke dashboard dengan pesan[cite: 7]
    if not kategori or not test_id or not user_id:
        flash("Sesi pengerjaan tes telah berakhir.", "warning")
        return redirect('/dashboard')

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # 3. Ambil data hasil dari database
        cursor.execute("SELECT tanggal, hasil_kategori FROM hasil WHERE id_user=%s AND test_id=%s", (user_id, test_id))
        data_db = cursor.fetchone()
        
        # Jika data belum masuk ke database, jangan redirect dulu, beri pesan error untuk debug[cite: 3]
        if not data_db:
            print(f"DEBUG: Data tidak ditemukan untuk user {user_id} dan test {test_id}")
            flash("Data hasil tes sedang diproses, silakan cek Riwayat Tes jika belum muncul.", "info")
            return redirect('/dashboard')

        # Normalisasi data (mengatasi jika return berupa tuple atau dict)
        if isinstance(data_db, dict):
            tanggal = data_db['tanggal']
            hasil_kategori_db = data_db['hasil_kategori']
        else:
            tanggal = data_db[0]
            hasil_kategori_db = data_db[1]

        # Inisialisasi variabel template
        pemenang_list = []
        labels = []
        values = []
        skor_grafik = {}
        skor_emosi = 0
        jumlah_soal = 0

        # ==========================================
        # LOGIKA PER KATEGORI[cite: 3, 6]
        # ==========================================
        if kategori == 'K001':
            skor_raw = hitung_k001(cursor, user_id, test_id)
            print(f"DEBUG K001 skor_raw: {skor_raw} | user={user_id} | test_id={test_id}")
            total = sum(skor_raw.values()) or 1
            persen = {k: round((v / total) * 100) for k, v in skor_raw.items()}
            urut_skor = sorted(persen.items(), key=lambda x: x[1], reverse=True)
            
            rekomendasi_map = {
                'linguistik': {'nama': 'Linguistik', 'desk': 'Mahir menggunakan kata-kata secara efektif.'},
                'logika_matematika': {'nama': 'Logika', 'desk': 'Ahli dalam menganalisis masalah secara logis.'},
                'spasial': {'nama': 'Visual Spasial', 'desk': 'Berpikir dalam gambar dan visualisasi.'},
                'kinestetik': {'nama': 'Kinestetik', 'desk': 'Koordinasi fisik yang kuat.'},
                'musikal': {'nama': 'Musikal', 'desk': 'Peka terhadap nada, ritme, dan suara.'},
                'interpersonal': {'nama': 'Interpersonal', 'desk': 'Paham dinamika sosial dan orang lain.'},
                'intrapersonal': {'nama': 'Intrapersonal', 'desk': 'Kesadaran mendalam terhadap emosi diri.'},
                'naturalis': {'nama': 'Naturalis', 'desk': 'Keahlian mengenali pola alam.'}
            }

            labels = list(persen.keys())
            values = list(persen.values())
            skor_grafik = persen  # pastikan skor_grafik terisi
            for i in range(min(2, len(urut_skor))):
                key, _ = urut_skor[i]
                det = rekomendasi_map.get(key, {'nama': key, 'desk': ''})
                pemenang_list.append({'nama': det['nama'], 'desk': det['desk']})

        elif kategori == 'K002':
            # MBTI: Cukup pass, data diambil template via variabel 'hasil'[cite: 3]
            pass 

        elif kategori == 'K003':
            _, skor_grafik = hitung_k003(cursor, user_id, test_id)
            print(f"DEBUG K003 skor_grafik: {skor_grafik} | user={user_id} | test_id={test_id}")
            urut_skor = sorted(skor_grafik.items(), key=lambda x: x[1], reverse=True)
            saran_map = {
                'Visual': 'Kamu belajar paling efektif melalui gambar, diagram, warna, dan peta konsep.',
                'Auditory': 'Kamu mudah memahami materi melalui penjelasan lisan, diskusi, atau mendengarkan.',
                'Kinesthetic': 'Kamu belajar terbaik lewat praktik langsung, simulasi, dan gerakan fisik.'
            }
            
            for i in range(min(2, len(urut_skor))):
                key, _ = urut_skor[i]
                if key in saran_map:
                    pemenang_list.append({'nama': key, 'desk': saran_map.get(key, '')})

        elif kategori == 'K004':
            skor_emosi, jumlah_soal = hitung_k004(cursor, user_id, test_id)
            interpretasi = get_interpretasi_k004(skor_emosi, jumlah_soal)
            pemenang_list = [{'nama': interpretasi['kategori'], 'desk': interpretasi['deskripsi']}]

    except Exception as e:
        print(f"🔥 ERROR PROSES HASIL: {e}")
        flash(f"Terjadi kesalahan saat memproses hasil: {str(e)}", "danger")
        return redirect('/dashboard')
    finally:
        # Menutup satu kali secara aman di block finally
        if conn:
            conn.close()

    # 4. Mapping Template & Render
    templates = {
        'K001': 'hasil.html',
        'K002': 'hasil_mbti.html',
        'K003': 'hasil_gaya.html',
        'K004': 'hasil_emosi.html'
    }

    return render_template(
        templates.get(kategori, 'dashboard.html'),
        hasil=hasil_kategori_db, # PENTING untuk MBTI agar tidak "Unknown"[cite: 3]
        pemenang_list=pemenang_list,
        skor=skor_emosi if kategori == 'K004' else skor_grafik,
        labels=labels,
        values=values,
        jumlah_soal=jumlah_soal,
        tanggal=tanggal,
        kategori=kategori,
        kategori_nama="Hasil Analisis Psikotest"
    )
    
    
# =========================
# PETUNJUK
# =========================
@app.route('/petunjuk')
def petunjuk():
    if not is_login():
        return redirect('/login')

    kategori = request.args.get('kategori')

    data_map = {
        'K001': {
            'judul': 'Tes Kecerdasan Majemuk',
            'isi': 'Tes ini akan mengidentifikasi jenis kecerdasan dominan kamu berdasarkan teori Multiple Intelligence.',
            'waktu': '10 menit',
            'jumlah_soal': f'{SOAL_LIMIT["K001"]} soal',
            'instruksi': 'Pilih skala 1-5 sesuai dengan tingkat kesetujuan kamu terhadap pernyataan.'
        },
        'K002': {
            'judul': 'Tes Kepribadian MBTI',
            'isi': 'Tes ini akan mengungkap tipe kepribadian kamu berdasarkan indikator Myers-Briggs.',
            'waktu': '10 menit',
            'jumlah_soal': f'{SOAL_LIMIT["K002"]} soal',
            'instruksi': 'Pilih A atau B sesuai dengan kecenderungan kamu.'
        },
        'K003': {
            'judul': 'Tes Gaya Belajar',
            'isi': 'Temukan gaya belajar yang paling efektif untuk kamu.',
            'waktu': '10 menit',
            'jumlah_soal': f'{SOAL_LIMIT["K003"]} soal',
            'instruksi': 'Pilih skala 1-5 sesuai dengan kebiasaan belajar kamu.'
        },
        'K004': {
            'judul': 'Kesejahteraan Emosi',
            'isi': 'Mengukur kondisi kesejahteraan emosional kamu saat ini.',
            'waktu': '10 menit',
            'jumlah_soal': f'{SOAL_LIMIT["K004"]} soal',
            'instruksi': 'Jawablah pertanyaan sesuai dengan perasaan kamu dalam 2 minggu terakhir.'
        }
    }

    data = data_map.get(kategori)

    if not data:
        flash("Kategori tidak ditemukan.", "danger")
        return redirect('/dashboard')

    return render_template('petunjuk.html', data=data, kategori=kategori)

# =========================
# DATA SISWA (MASTER DATA)
# =========================
@app.route('/admin/data_siswa')
def data_siswa():
    # 1. Proteksi Akses: Pastikan hanya admin 
    if session.get('role') != 'admin':
        flash("Akses ditolak!", "danger")
        return redirect('/login')

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # 2. Ambil filter jurusan & kelas dari request URL
        jurusan_filter = request.args.get('jurusan', 'semua')
        kelas_filter = request.args.get('kelas', 'semua')

        # 3. Ambil daftar jurusan unik untuk dropdown filter di HTML
        cursor.execute("""
            SELECT DISTINCT jurusan FROM users 
            WHERE role = 'siswa' AND jurusan IS NOT NULL AND jurusan != ''
        """)
        raw_jur = cursor.fetchall()
        daftar_jurusan = [r['jurusan'] if isinstance(r, dict) else r[0] for r in raw_jur]

        # 3b. Ambil daftar kelas unik untuk dropdown filter kelas
        cursor.execute("""
            SELECT DISTINCT kelas FROM users 
            WHERE role = 'siswa' AND kelas IS NOT NULL AND kelas != ''
            ORDER BY kelas ASC
        """)
        raw_kelas = cursor.fetchall()
        daftar_kelas = [r['kelas'] if isinstance(r, dict) else r[0] for r in raw_kelas]

        # 4. Kueri Utama: Ambil Data Siswa + ID Hasil Terakhir + Progres Tes
        base_query = """
            SELECT u.*, 
            (SELECT id_hasil FROM hasil WHERE id_user = u.id ORDER BY tanggal DESC LIMIT 1) as id_hasil_terakhir,
            (SELECT COUNT(DISTINCT id_kategori) FROM hasil WHERE id_user = u.id) as selesai
            FROM users u 
            WHERE u.role = 'siswa'
        """

        conditions = []
        params = []
        if jurusan_filter != 'semua':
            conditions.append("u.jurusan = %s")
            params.append(jurusan_filter)
        if kelas_filter != 'semua':
            conditions.append("u.kelas = %s")
            params.append(kelas_filter)

        if conditions:
            query = base_query + " AND " + " AND ".join(conditions) + " ORDER BY u.nama ASC"
        else:
            query = base_query + " ORDER BY u.nama ASC"

        cursor.execute(query, params if params else ())
        
        raw_siswa = cursor.fetchall()

        # 5. Proses Data ke Dictionary
        semua_siswa = []
        for s in raw_siswa:
            # Konversi Row ke Dictionary jika driver MySQL Anda mengembalikan Tuple
            if not isinstance(s, dict):
                cols = [desc[0] for desc in cursor.description]
                siswa_dict = dict(zip(cols, s))
            else:
                siswa_dict = dict(s)
            
            # Normalisasi kolom Jenis Kelamin agar s.jk di HTML tidak error
            if 'jenis_kelamin' in siswa_dict:
                siswa_dict['jk'] = siswa_dict['jenis_kelamin']
            elif 'gender' in siswa_dict:
                siswa_dict['jk'] = siswa_dict['gender']
            
            # Tambahan: Pastikan NIS tersedia (menggantikan NISN sesuai revisi)
            if 'nis' not in siswa_dict and 'nisn' in siswa_dict:
                siswa_dict['nis'] = siswa_dict['nisn']

            semua_siswa.append(siswa_dict)

    except Exception as e:
        print(f"🔥 Error pada fungsi data_siswa: {e}")
        semua_siswa, daftar_jurusan, daftar_kelas = [], [], []
    finally:
        conn.close()

    # 6. Lempar data ke template data_siswa_4.html
    return render_template(
        'data_siswa.html', 
        siswa=semua_siswa, 
        daftar_jurusan=daftar_jurusan,
        daftar_kelas=daftar_kelas
    )


# =========================
# ADMIN DASHBOARD
# =========================
@app.route('/admin_dashboard')
@admin_required  # Kunci akses otomatis[cite: 3]
def admin_dashboard():
    conn = get_connection()
    cursor = conn.cursor()

    # --- HELPER INTERNAL ---
    def get_angka(cur):
        row = cur.fetchone()
        if not row: return 0
        if isinstance(row, dict): return list(row.values())[0]
        return row[0]

    def ke_dictionary(cur):
        rows = cur.fetchall()
        if not rows: return []
        if isinstance(rows[0], dict): return rows
        cols = [desc[0] for desc in cur.description]
        return [dict(zip(cols, r)) for r in rows]

    def bersihkan_jurusan(j):
        if not j or str(j).strip() == '' or str(j).lower() == 'none':
            return 'UMUM'
        return str(j).strip().upper()

    try:
        # 1. Hitung Total Siswa Terdaftar (role='siswa')
        cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'siswa'")
        total_siswa = get_angka(cursor)

        # 2. Hitung Total Siswa Tuntas (Menyelesaikan tepat 4 kategori tes)[cite: 8, 9]
        cursor.execute("""
            SELECT COUNT(DISTINCT h_lengkap.id_user) FROM (
                SELECT id_user FROM hasil GROUP BY id_user HAVING COUNT(DISTINCT id_kategori) = 4
            ) h_lengkap
            JOIN users u ON h_lengkap.id_user = u.id 
            WHERE u.role = 'siswa'
        """)
        total_tes = get_angka(cursor)

        # 3. Hitung Siswa Online (last_seen dalam 2 menit terakhir)
        cursor.execute("""
            SELECT COUNT(*) FROM users 
            WHERE role = 'siswa' AND last_seen >= NOW() - INTERVAL 2 MINUTE
        """)
        online_count = get_angka(cursor)

        # 4. Hitung Siswa Sedang Mengerjakan (Online tapi belum tuntas 4 kategori)[cite: 8]
        cursor.execute("""
            SELECT COUNT(DISTINCT j.id_user) 
            FROM jawaban_user j
            JOIN users u ON j.id_user = u.id
            WHERE u.role = 'siswa' 
            AND u.last_seen >= NOW() - INTERVAL 2 MINUTE
            AND j.id_user NOT IN (
                SELECT id_user FROM hasil GROUP BY id_user HAVING COUNT(DISTINCT id_kategori) = 4
            )
        """)
        working_count = get_angka(cursor)

        # 5. Ambil Log Aktivitas Terbaru (Limit 6 untuk dashboard)[cite: 8, 9]
        cursor.execute("SELECT * FROM log_aktivitas ORDER BY tanggal_waktu DESC LIMIT 6")
        logs = ke_dictionary(cursor)
        
        # 6. Leaderboard Progres Jurusan[cite: 8]
        cursor.execute("SELECT jurusan, COUNT(*) as total FROM users WHERE role='siswa' GROUP BY jurusan")
        raw_total = ke_dictionary(cursor)
        total_map = {}
        for r in raw_total:
            j_clean = bersihkan_jurusan(r['jurusan'])
            total_map[j_clean] = total_map.get(j_clean, 0) + r['total']

        cursor.execute("""
            SELECT u.jurusan, COUNT(DISTINCT h_lengkap.id_user) as tuntas 
            FROM (
                SELECT id_user FROM hasil GROUP BY id_user HAVING COUNT(DISTINCT id_kategori) = 4
            ) h_lengkap
            JOIN users u ON h_lengkap.id_user = u.id 
            WHERE u.role = 'siswa'
            GROUP BY u.jurusan
        """)
        raw_tuntas = ke_dictionary(cursor)
        tuntas_map = {}
        for r in raw_tuntas:
            j_clean = bersihkan_jurusan(r['jurusan'])
            tuntas_map[j_clean] = tuntas_map.get(j_clean, 0) + r['tuntas']

        leaderboard = []
        for jur, total in total_map.items():
            tuntas = tuntas_map.get(jur, 0)
            if tuntas > total: tuntas = total 
            persen = round((tuntas / total) * 100) if total > 0 else 0
            leaderboard.append({
                'jurusan': jur,
                'tuntas': tuntas,
                'total': total,
                'persen': persen
            })
        
        leaderboard = sorted(leaderboard, key=lambda x: x['persen'], reverse=True)

    except Exception as e:
        print(f"🔥 ERROR DASHBOARD: {e}")
        total_siswa, total_tes, online_count, working_count = 0, 0, 0, 0
        logs, leaderboard = [], []

    finally:
        conn.close()

    return render_template(
        'admin_dashboard.html', 
        total_siswa=total_siswa, 
        total_tes=total_tes, 
        online_count=online_count,
        working_count=working_count,
        logs=logs, 
        leaderboard=leaderboard, 
        user=session
    )

@app.before_request
def update_last_seen():
    if is_login():
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET last_seen = NOW() WHERE id = %s", (session.get('user_id'),))
            conn.commit()
            conn.close()
        except:
            pass

# =========================
# AKSI DATA SISWA
# =========================

@app.route('/admin/hapus_siswa/<id>')
@admin_required  # Proteksi akses khusus admin
def hapus_siswa(id):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # 1. Cari nama siswa dulu untuk keperluan Log
        cursor.execute("SELECT nama FROM users WHERE id = %s", (id,))
        siswa = cursor.fetchone()
        
        if siswa:
            # --- BAGIAN PENTING: Hapus jejak di tabel relasi dulu ---
            
            # Hapus data di tabel 'hasil'
            cursor.execute("DELETE FROM hasil WHERE id_user = %s", (id,))
            
            # Hapus data di tabel 'jawaban_user' (jika ada)
            cursor.execute("DELETE FROM jawaban_user WHERE id_user = %s", (id,))

            # 2. Setelah jejaknya bersih, baru hapus akun utamanya di tabel 'users'
            cursor.execute("DELETE FROM users WHERE id = %s", (id,))
            
            conn.commit()
            
            # Catat aksi admin ke dalam Log
            catat_log(
                nama_user=session.get('nama'), 
                role_user=session.get('role'), 
                aksi="HAPUS SISWA", 
                detail=f"Menghapus total data siswa: {siswa['nama']}"
            )
            flash(f"Siswa {siswa['nama']} dan seluruh hasil tesnya berhasil dihapus!", "success")
        else:
            flash("Siswa tidak ditemukan!", "danger")
            
    except Exception as e:
        conn.rollback() # Batalkan semua jika ada yang gagal di tengah jalan
        flash(f"Gagal menghapus: {e}", "danger")
        print(f"🔥 ERROR HAPUS SISWA: {e}")
    finally:
        conn.close()
        
    return redirect(url_for('data_siswa'))

# =========================
# RIWAYAT TES SISWA
# =========================
@app.route('/history')
def history():
    # Gunakan user_id yang konsisten dari session
    user_id = session.get('user_id') or session.get('id')
    if not user_id:
        return redirect(url_for('login'))
        
    conn = get_connection()
    cursor = conn.cursor() 

    # 1. Ambil data profil user (untuk Nama & NIS di area print)
    cursor.execute("SELECT nama, nis, jurusan FROM users WHERE id = %s", (user_id,))
    user_data = cursor.fetchone()
    
    if user_data:
        # Menangani hasil baik berupa tuple maupun dictionary[cite: 6]
        if isinstance(user_data, tuple):
            session['nama'] = user_data[0]
            session['nis'] = user_data[1]
            session['jurusan'] = user_data[2]
        else:
            session['nama'] = user_data['nama']
            session['nis'] = user_data['nis']
            session['jurusan'] = user_data.get('jurusan', '-')

    # 2. Ambil data riwayat tes (DITAMBAHKAN id_hasil AGAR TIDAK 404)[cite: 3, 6]
    query = """
        SELECT 
            id_hasil,
            DATE_FORMAT(tanggal, '%%d %%M %%Y') as tanggal,
            id_kategori as kategori,
            hasil_kategori as hasil
        FROM hasil 
        WHERE id_user = %s
        ORDER BY tanggal DESC
    """
    cursor.execute(query, (user_id,))
    raw_results = cursor.fetchall()
    
    results = []
    for row in raw_results:
        # Pastikan id_hasil masuk ke dalam list results agar terbaca di HTML[cite: 3, 6]
        if isinstance(row, dict):
            results.append(row)
        else:
            results.append({
                'id_hasil': row[0],
                'tanggal': row[1], 
                'kategori': row[2], 
                'hasil': row[3]
            })
            
    conn.close()
    return render_template('history.html', results=results)

# =========================
# EDIT DATA SISWA
# =========================

@app.route('/admin/edit_siswa/<id>', methods=['GET', 'POST'])
@admin_required  # Proteksi akses otomatis khusus role admin
def edit_siswa(id):
    if request.method == 'POST':
        nama_baru = request.form.get('nama')
        nis_baru = request.form.get('nis')  
        email_baru = None  # email tidak digunakan
        jurusan_baru = request.form.get('jurusan')
        kelas_baru = request.form.get('kelas')
        jk_baru = request.form.get('jk') 

        conn = get_connection()
        cursor = conn.cursor()
        try:
            # PERBAIKAN FINAL: Sesuai dengan database, nama kolomnya adalah 'gender'
            cursor.execute("""
                UPDATE users 
                SET nama = %s, nis = %s, jurusan = %s, kelas = %s, gender = %s 
                WHERE id = %s
            """, (nama_baru, nis_baru, jurusan_baru, kelas_baru, jk_baru, id))
            conn.commit()

            catat_log(
                nama_user=session.get('nama'), 
                role_user=session.get('role'), 
                aksi="EDIT SISWA", 
                detail=f"Mengubah data siswa: {nama_baru} (NIS: {nis_baru}, Gender: {jk_baru})"
            )
            
            flash(f"Data {nama_baru} berhasil diperbarui!", "success")
            return redirect(url_for('data_siswa'))
            
        except Exception as e:
            conn.rollback()
            flash(f"Gagal update: {e}", "danger")
            return redirect(url_for('edit_siswa', id=id))
        finally:
            conn.close()

    # METHOD GET (Menampilkan Form)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM users WHERE id = %s", (id,))
        siswa = cursor.fetchone()
    finally:
        conn.close()

    if not siswa:
        flash("Siswa tidak ditemukan!", "danger")
        return redirect(url_for('data_siswa'))

    return render_template('edit_siswa.html', s=siswa)

# ============================================================
# TAMBAHKAN ROUTE INI KE app.py
# Letakkan di bawah route admin_riwayat_siswa yang sudah ada
# ============================================================

@app.route('/admin/rekap')
@admin_required
def rekap():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Ambil semua siswa beserta hasil 4 tes mereka dalam 1 query
        cursor.execute("""
            SELECT 
                u.id,
                u.nama,
                u.nis,
                u.jurusan,
                u.kelas,
                u.gender,
                MAX(CASE WHEN h.id_kategori = 'K001' THEN h.hasil_kategori END) AS kecerdasan,
                MAX(CASE WHEN h.id_kategori = 'K001' THEN h.deskripsi END) AS deskripsi_kecerdasan,
                MAX(CASE WHEN h.id_kategori = 'K002' THEN h.hasil_kategori END) AS mbti,
                MAX(CASE WHEN h.id_kategori = 'K002' THEN h.deskripsi END) AS deskripsi_mbti,
                MAX(CASE WHEN h.id_kategori = 'K003' THEN h.hasil_kategori END) AS gaya_belajar,
                MAX(CASE WHEN h.id_kategori = 'K003' THEN h.deskripsi END) AS deskripsi_gaya,
                MAX(CASE WHEN h.id_kategori = 'K004' THEN h.hasil_kategori END) AS emosi,
                MAX(CASE WHEN h.id_kategori = 'K004' THEN h.deskripsi END) AS deskripsi_emosi,
                COUNT(DISTINCT h.id_kategori) AS jumlah_tes_selesai,
                MIN(h.tanggal) AS tgl_ujian
            FROM users u
            LEFT JOIN hasil h ON u.id = h.id_user
            WHERE u.role = 'siswa'
            GROUP BY u.id, u.nama, u.nis, u.jurusan, u.kelas, u.gender
            ORDER BY u.nama ASC
        """)
        rows = cursor.fetchall()

        # Konversi ke dictionary jika belum
        if rows and not isinstance(rows[0], dict):
            cols = [d[0] for d in cursor.description]
            rekap_data = [dict(zip(cols, r)) for r in rows]
        else:
            rekap_data = rows or []

        # Hitung statistik ringkasan untuk header
        total_siswa = len(rekap_data)
        sudah_semua = sum(1 for r in rekap_data if r['jumlah_tes_selesai'] == 4)
        belum_tes   = sum(1 for r in rekap_data if r['jumlah_tes_selesai'] == 0)
        sedang_proses = total_siswa - sudah_semua - belum_tes

    except Exception as e:
        print(f"Error rekap: {e}")
        rekap_data = []
        total_siswa = sudah_semua = belum_tes = sedang_proses = 0
    finally:
        conn.close()

    return render_template('admin/rekap.html',
        rekap=rekap_data,
        total_siswa=total_siswa,
        sudah_semua=sudah_semua,
        belum_tes=belum_tes,
        sedang_proses=sedang_proses
    )



# =========================
# ADMIN: RIWAYAT TES
# =========================
@app.route('/admin/riwayat_tes')
@admin_required
def riwayat_tes():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT
                u.id,
                u.nama,
                u.nis,
                u.jurusan,
                u.kelas,
                MAX(CASE WHEN h.id_kategori = 'K001' THEN h.hasil_kategori END) AS kecerdasan,
                MAX(CASE WHEN h.id_kategori = 'K001' THEN h.deskripsi END)      AS deskripsi_kecerdasan,
                MAX(CASE WHEN h.id_kategori = 'K002' THEN h.hasil_kategori END) AS mbti,
                MAX(CASE WHEN h.id_kategori = 'K002' THEN h.deskripsi END)      AS deskripsi_mbti,
                MAX(CASE WHEN h.id_kategori = 'K003' THEN h.hasil_kategori END) AS gaya_belajar,
                MAX(CASE WHEN h.id_kategori = 'K003' THEN h.deskripsi END)      AS deskripsi_gaya,
                MAX(CASE WHEN h.id_kategori = 'K004' THEN h.hasil_kategori END) AS emosi,
                MAX(CASE WHEN h.id_kategori = 'K004' THEN h.deskripsi END)      AS deskripsi_emosi,
                COUNT(DISTINCT h.id_kategori) AS jumlah_tes_selesai,
                MIN(h.tanggal) AS tgl_ujian
            FROM users u
            LEFT JOIN hasil h ON u.id = h.id_user
            WHERE u.role = 'siswa'
            GROUP BY u.id, u.nama, u.nis, u.jurusan, u.kelas
            ORDER BY u.nama ASC
        """)
        rows = cursor.fetchall()
        if rows and not isinstance(rows[0], dict):
            cols = [d[0] for d in cursor.description]
            data = [dict(zip(cols, r)) for r in rows]
        else:
            data = rows or []
    except Exception as e:
        print(f"Error riwayat_tes: {e}")
        data = []
    finally:
        conn.close()

    return render_template('admin/riwayat_tes.html', data=data)



@app.route('/admin/tambah_admin', methods=['GET', 'POST'])
@admin_required  
def tambah_admin():
    if session.get('role') != 'admin':
        flash("Akses ditolak!", "danger")
        return redirect(url_for('login'))

    if request.method == 'POST':
        nama = request.form.get('nama')
        nis = request.form.get('nis')
        password_raw = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not nama or not nis or not password_raw:
            flash("Semua kolom wajib diisi!", "warning")
            return redirect(url_for('tambah_admin'))

        if password_raw != confirm_password:
            flash("Konfirmasi password tidak cocok!", "danger")
            return redirect(url_for('tambah_admin'))

        password_hashed = generate_password_hash(password_raw)
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO users (id, nama, nis, password, role, login_type)
                VALUES (%s, %s, %s, %s, 'admin', 'manual')
            """, (str(uuid.uuid4())[:8], nama, nis, password_hashed))
            conn.commit()
            catat_log(
                nama_user=session.get('nama'),
                role_user=session.get('role'),
                aksi="BUAT ADMIN BARU",
                detail=f"Menambahkan admin baru: {nama} (NIS: {nis})"
            )
            flash(f"Akun Admin untuk {nama} berhasil dibuat!", "success")
            return redirect(url_for('tambah_admin'))
        except Exception as e:
            conn.rollback()
            flash("Gagal membuat akun: NIS mungkin sudah terdaftar.", "danger")
            print(f"Error Tambah Admin: {e}")
        finally:
            conn.close()

    # Ambil daftar semua admin
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT id, nama, nis, role 
            FROM users 
            WHERE role IN ('admin', 'super_admin') 
            ORDER BY role DESC, nama ASC
        """)
        raw_admins = cursor.fetchall()
        admins = []
        for a in raw_admins:
            if not isinstance(a, dict):
                cols = [desc[0] for desc in cursor.description]
                admins.append(dict(zip(cols, a)))
            else:
                admins.append(a)
    except Exception as e:
        print(f"Error ambil daftar admin: {e}")
        admins = []
    finally:
        conn.close()

    return render_template('admin/tambah_admin.html', admins=admins)


@app.route('/admin/hapus_admin/<id>', methods=['POST'])
@admin_required
def hapus_admin(id):
    if id == session.get('user_id'):
        flash("Tidak bisa menghapus akun Anda sendiri!", "danger")
        return redirect(url_for('tambah_admin'))

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT nama, role FROM users WHERE id = %s", (id,))
        admin = cursor.fetchone()
        if not admin:
            flash("Akun tidak ditemukan!", "danger")
            return redirect(url_for('tambah_admin'))

        nama_admin = admin['nama'] if isinstance(admin, dict) else admin[0]
        role_admin = admin['role'] if isinstance(admin, dict) else admin[1]

        if role_admin == 'super_admin':
            flash("Akun Super Admin tidak bisa dihapus!", "danger")
            return redirect(url_for('tambah_admin'))

        cursor.execute("DELETE FROM users WHERE id = %s AND role = 'admin'", (id,))
        conn.commit()
        catat_log(
            nama_user=session.get('nama'),
            role_user=session.get('role'),
            aksi="HAPUS ADMIN",
            detail=f"Menghapus akun admin: {nama_admin}"
        )
        flash(f"Akun admin {nama_admin} berhasil dihapus.", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Gagal menghapus akun: {e}", "danger")
        print(f"Error Hapus Admin: {e}")
    finally:
        conn.close()

    return redirect(url_for('tambah_admin'))

# ==========================================
# ADMIN: LIHAT RIWAYAT DETAIL SISWA
# ==========================================
@app.route('/admin/riwayat_siswa/<id_user>')
@admin_required
def admin_riwayat_siswa(id_user):
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # 1. Ambil data profil siswa untuk ditampilkan di judul halaman
        cursor.execute("SELECT id, nama, nis, jurusan, kelas FROM users WHERE id = %s", (id_user,))
        raw_siswa = cursor.fetchone()
        
        if not raw_siswa:
            flash("Siswa tidak ditemukan!", "danger")
            return redirect(url_for('data_siswa'))

        # Normalisasi ke dict agar template bisa akses siswa['nama'] dll
        if not isinstance(raw_siswa, dict):
            cols = [desc[0] for desc in cursor.description]
            siswa = dict(zip(cols, raw_siswa))
        else:
            siswa = raw_siswa

        # 2. Ambil seluruh riwayat tes yang pernah dikerjakan siswa ini
        cursor.execute("""
            SELECT h.id_hasil, h.id_kategori, h.hasil_kategori, h.tanggal,
                CASE h.id_kategori
                    WHEN 'K001' THEN 'Kecerdasan Majemuk'
                    WHEN 'K002' THEN 'Kepribadian MBTI'
                    WHEN 'K003' THEN 'Gaya Belajar'
                    WHEN 'K004' THEN 'Kesejahteraan Emosi'
                    ELSE h.id_kategori
                END AS nama_kategori
            FROM hasil h
            WHERE h.id_user = %s 
            ORDER BY h.tanggal DESC
        """, (id_user,))
        
        raw_riwayat = cursor.fetchall()
        
        # Konversi data ke dictionary
        riwayat = []
        if raw_riwayat:
            for r in raw_riwayat:
                if not isinstance(r, dict):
                    cols = [desc[0] for desc in cursor.description]
                    riwayat.append(dict(zip(cols, r)))
                else:
                    riwayat.append(r)
                    
    except Exception as e:
        print(f"🔥 ERROR RIWAYAT ADMIN: {e}")
        riwayat = []
    finally:
        conn.close()

    # Lempar datanya ke file HTML baru yang akan kita buat nanti
    return render_template('admin_riwayat_siswa.html', siswa=siswa, riwayat=riwayat)


# =========================
# ADMIN: EDIT SOAL
# =========================
@app.route('/admin/edit_soal/<int:id_soal>', methods=['GET', 'POST'])
@admin_required
def edit_soal(id_soal):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == 'POST':
        pertanyaan = request.form.get('pertanyaan')
        sub_kategori = request.form.get('sub_kategori')
        gaya = request.form.get('gaya')
        tipe = request.form.get('tipe')
        opsi_a = request.form.get('opsi_a')
        opsi_b = request.form.get('opsi_b')

        try:
            cursor.execute("""
                UPDATE soal 
                SET pertanyaan=%s, sub_kategori=%s, gaya=%s, tipe=%s, opsi_a=%s, opsi_b=%s
                WHERE id_soal=%s
            """, (pertanyaan, sub_kategori, gaya, tipe, opsi_a, opsi_b, id_soal))
            conn.commit()

            catat_log(
                nama_user=session.get('nama'),
                role_user=session.get('role'),
                aksi="EDIT SOAL",
                detail=f"Mengubah soal ID: {id_soal}"
            )
            flash("Soal berhasil diperbarui!", "success")
        except Exception as e:
            conn.rollback()
            flash(f"Gagal edit soal: {e}", "danger")
            print(f"🔥 ERROR EDIT SOAL: {e}")
        finally:
            conn.close()
        return redirect(url_for('daftar_soal'))

    # METHOD GET — tampilkan form edit dengan data soal yang ada
    try:
        cursor.execute("SELECT * FROM soal WHERE id_soal = %s", (id_soal,))
        soal = cursor.fetchone()
    finally:
        conn.close()

    if not soal:
        flash("Soal tidak ditemukan!", "danger")
        return redirect(url_for('daftar_soal'))

    return render_template('admin/edit_soal.html', soal=soal)


# =========================
# ADMIN: HAPUS SOAL
# =========================
@app.route('/admin/hapus_soal/<int:id_soal>', methods=['POST'])
@admin_required
def hapus_soal(id_soal):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # Hapus jawaban siswa yang terkait soal ini dulu
        cursor.execute("DELETE FROM jawaban_user WHERE id_soal = %s", (id_soal,))
        # Baru hapus soalnya
        cursor.execute("DELETE FROM soal WHERE id_soal = %s", (id_soal,))
        conn.commit()

        catat_log(
            nama_user=session.get('nama'),
            role_user=session.get('role'),
            aksi="HAPUS SOAL",
            detail=f"Menghapus soal ID: {id_soal}"
        )
        flash("Soal berhasil dihapus!", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Gagal hapus soal: {e}", "danger")
        print(f"🔥 ERROR HAPUS SOAL: {e}")
    finally:
        conn.close()
    return redirect(url_for('daftar_soal'))


@app.route('/admin/bank_soal')
@admin_required
def bank_soal():
    """Halaman manajemen bank soal: tampilkan jumlah soal per kategori vs limit yang aktif."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT id_kategori, COUNT(*) as total
            FROM soal
            GROUP BY id_kategori
            ORDER BY id_kategori ASC
        """)
        rows = cursor.fetchall()
        if rows and not isinstance(rows[0], dict):
            cols = [d[0] for d in cursor.description]
            bank_data = [dict(zip(cols, r)) for r in rows]
        else:
            bank_data = rows or []

        # Inject limit aktif ke setiap baris
        for b in bank_data:
            kat = b['id_kategori']
            b['limit_aktif'] = SOAL_LIMIT.get(kat, '-')
            total = b['total']
            limit = SOAL_LIMIT.get(kat, total)
            b['ditampilkan'] = min(total, limit)

    except Exception as e:
        print(f"🔥 ERROR BANK SOAL: {e}")
        bank_data = []
    finally:
        conn.close()

    return render_template('admin/bank_soal.html', bank=bank_data, soal_limit=SOAL_LIMIT)


@app.route('/admin/reset_jawaban_kategori', methods=['POST'])
@admin_required
def reset_jawaban_kategori():
    """Reset semua jawaban & hasil pada kategori tertentu (untuk uji coba ulang bank soal)."""
    kategori = request.form.get('kategori')
    if kategori not in SOAL_LIMIT:
        flash("Kategori tidak valid.", "danger")
        return redirect(url_for('bank_soal'))

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            DELETE FROM jawaban_user
            WHERE id_soal IN (SELECT id_soal FROM soal WHERE id_kategori = %s)
        """, (kategori,))
        cursor.execute("DELETE FROM hasil WHERE id_kategori = %s", (kategori,))
        conn.commit()
        catat_log(
            nama_user=session.get('nama'),
            role_user=session.get('role'),
            aksi="RESET BANK SOAL",
            detail=f"Reset semua jawaban & hasil kategori {kategori}"
        )
        flash(f"Semua jawaban & hasil untuk {kategori} berhasil direset.", "success")
    except Exception as e:
        conn.rollback()
        flash(f"Gagal reset: {e}", "danger")
        print(f"🔥 ERROR RESET BANK: {e}")
    finally:
        conn.close()

    return redirect(url_for('bank_soal'))



@app.route('/admin/log_data')
@admin_required
def log_data():
    # Ambil semua data dari form filter HTML
    search_query = request.args.get('search', '')
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    jurusan = request.args.get('jurusan', '')
    kategori = request.args.get('kategori', '')

    conn = get_connection()
    cursor = conn.cursor()

    # Kueri Dasar
    sql = "SELECT l.*, u.jurusan FROM log_aktivitas l LEFT JOIN users u ON l.nama_user = u.nama WHERE 1=1"
    params = []

    # 1. Filter Cari Nama / Aksi
    if search_query:
        sql += " AND l.nama_user LIKE %s"
        params.append(f"%{search_query}%")

    # 2. Filter Tanggal Mulai
    if start_date:
        sql += " AND DATE(l.tanggal_waktu) >= %s"
        params.append(start_date)

    # 3. Filter Tanggal Selesai
    if end_date:
        sql += " AND DATE(l.tanggal_waktu) <= %s"
        params.append(end_date)

    # 4. Filter Jurusan
    if jurusan and jurusan != 'semua':
        sql += " AND u.jurusan = %s"
        params.append(jurusan)

    # 5. Filter Kategori Tes (Nyari kata kunci K001, K002 di kolom aksi/detail)
    if kategori and kategori != 'semua':
        sql += " AND (l.aksi LIKE %s OR l.detail LIKE %s)"
        params.extend([f"%{kategori}%", f"%{kategori}%"])

    sql += " ORDER BY l.tanggal_waktu DESC"
    
    cursor.execute(sql, tuple(params))
    logs = cursor.fetchall()
    conn.close()

    return render_template('admin/log_data.html', logs=logs)


# =========================
# LOGOUT
# =========================
@app.route('/logout')
def logout():
    session.clear()
    flash("Anda telah logout.", "info")
    return redirect('/login')

app.jinja_env.globals.update(enumerate=enumerate)

# =========================
# ERROR HANDLER
# =========================
@app.errorhandler(404)
def page_not_found(e):
    return "404 - halaman tidak ditemukan", 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)