import pymysql  

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="psikotest_smkn2",
        cursorclass=pymysql.cursors.DictCursor
    )

def catat_log(nama_user, role_user, aksi, detail):
    """Fungsi pembantu untuk merekam aktivitas secara otomatis"""
    if not nama_user:
        nama_user = 'Anonim'
    if not role_user:
        role_user = 'sistem'
        
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO log_aktivitas (nama_user, role_user, aksi, detail)
            VALUES (%s, %s, %s, %s)
        """, (nama_user, role_user, aksi, detail))
        conn.commit()
    except Exception as e:
        print(f"Gagal mencatat log: {e}")
    finally:
        # Cek apakah koneksi masih terbuka sebelum ditutup
        if 'conn' in locals() and conn.open: 
            cursor.close()
            conn.close()