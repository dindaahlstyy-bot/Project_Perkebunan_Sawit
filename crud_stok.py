from koneksi import koneksi

class crud_stok:
    def __init__(self):
        self.conn = koneksi()
        self.cur = self.conn.cursor()

    def get_all(self):
        self.cur.execute("""
        SELECT s.id_stok, b.nama_bahan_baku, s.stok_masuk, s.stok_keluar, s.tanggal, s.keterangan
        FROM stok s
        JOIN bahan_baku b ON s.id_bahan_baku = b.id_bahan_baku
        """)
        return self.cur.fetchall()

    def search(self, query):
        sql = """
        SELECT s.id_stok, b.nama_bahan_baku, s.stok_masuk, s.stok_keluar, s.tanggal, s.keterangan
        FROM stok s
        JOIN bahan_baku b ON s.id_bahan_baku = b.id_bahan_baku
        WHERE s.id_stok LIKE %s OR b.nama_bahan_baku LIKE %s
        """
        self.cur.execute(sql, (f"%{query}%", f"%{query}%"))
        return self.cur.fetchall()

    def is_bahan_exists(self, nama_barang):
        self.cur.execute("SELECT COUNT(*) FROM bahan_baku WHERE LOWER(nama_bahan_baku) = LOWER(%s)", (nama_barang.strip(),))
        return self.cur.fetchone()[0] > 0

    def insert(self, id_bb, masuk, keluar, tanggal, ket):
        sql = """
        INSERT INTO stok(id_bahan_baku, stok_masuk, stok_keluar, tanggal, keterangan)
        VALUES (%s, %s, %s, %s, %s)
        """
        self.cur.execute(sql, (id_bb, masuk, keluar, tanggal, ket))
        self.conn.commit()
        return True

    def delete(self, id_stok):
        sql = "DELETE FROM stok WHERE id_stok=%s"
        self.cur.execute(sql, (id_stok,))
        self.conn.commit()
        return True

    def save(self, kode, nama_barang, jumlah, harga):
        # Get id_bahan_baku from nama_bahan_baku (case-insensitive and trim spaces)
        nama_barang = nama_barang.strip()
        self.cur.execute("SELECT id_bahan_baku FROM bahan_baku WHERE LOWER(nama_bahan_baku) = LOWER(%s)", (nama_barang,))
        result = self.cur.fetchone()
        if not result:
            return False  # nama not found
        id_bb = result[0]
        sql = "INSERT INTO stok(id_bahan_baku, stok_masuk, stok_keluar, tanggal, keterangan) VALUES (%s, %s, %s, CURDATE(), %s)"
        try:
            self.cur.execute(sql, (id_bb, jumlah, harga, 'Masuk'))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error saving stok: {e}")
            self.conn.rollback()
            return False

    def generate_kode(self):
        self.cur.execute("SELECT MAX(id_stok) FROM stok")
        result = self.cur.fetchone()
        if result[0] is None:
            return "STK001"
        else:
            num = int(result[0][3:]) + 1
            return f"STK{num:03d}"
