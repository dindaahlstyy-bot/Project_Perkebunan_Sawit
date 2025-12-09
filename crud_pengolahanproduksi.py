from koneksi import koneksi

class crud_pengolahanproduksi:
    def __init__(self):
        self.conn = koneksi()
        self.cur = self.conn.cursor()

    def get_all(self):
        self.cur.execute("SELECT * FROM pengolahan_produksi")
        return self.cur.fetchall()

    def search(self, query):
        sql = "SELECT * FROM pengolahan_produksi WHERE id_pengolahan LIKE %s OR kode_produksi LIKE %s"
        self.cur.execute(sql, (f"%{query}%", f"%{query}%"))
        return self.cur.fetchall()

    def is_id_exists(self, idp):
        self.cur.execute("SELECT COUNT(*) FROM pengolahan_produksi WHERE id_pengolahan = %s", (idp,))
        return self.cur.fetchone()[0] > 0

    def is_bahan_exists(self, id_bahan):
        self.cur.execute("SELECT COUNT(*) FROM bahan_baku WHERE id_bahan_baku = %s", (id_bahan,))
        return self.cur.fetchone()[0] > 0

    def insert(self, idp, kode, bahan, jumlah, tanggal, status):
        sql = "INSERT INTO pengolahan_produksi(id_pengolahan, kode_produksi, id_bahan_baku, jumlah_produksi, tanggal_produksi, status) VALUES (%s, %s, %s, %s, %s, %s)"
        data = (idp, kode, bahan, jumlah, tanggal, status)
        try:
            self.cur.execute(sql, data)
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error inserting pengolahan produksi: {e}")
            self.conn.rollback()
            return False

    def update(self, idp, kode, bahan, jumlah, tanggal, status):
        sql = """
        UPDATE pengolahan_produksi
        SET kode_produksi=%s, id_bahan_baku=%s, jumlah_produksi=%s, tanggal_produksi=%s, status=%s
        WHERE id_pengolahan=%s
        """
        data = (kode, bahan, jumlah, tanggal, status, idp)
        self.cur.execute(sql, data)
        self.conn.commit()
        return True

    def delete(self, idp):
        sql = "DELETE FROM pengolahan_produksi WHERE id_pengolahan=%s"
        self.cur.execute(sql, (idp,))
        self.conn.commit()
        return True

    def close(self):
        self.cur.close()
        self.conn.close()
