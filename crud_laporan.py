from koneksi import koneksi

class crud_laporan:
    def __init__(self):
        self.conn = koneksi()
        self.cur = self.conn.cursor()

    def get_all(self):
        self.cur.execute("SELECT * FROM laporan")
        return self.cur.fetchall()

    def search(self, query):
        sql = "SELECT * FROM laporan WHERE id_laporan LIKE %s OR periode LIKE %s"
        self.cur.execute(sql, (f"%{query}%", f"%{query}%"))
        return self.cur.fetchall()

    def is_id_exists(self, id_laporan):
        self.cur.execute("SELECT COUNT(*) FROM laporan WHERE id_laporan = %s", (id_laporan,))
        return self.cur.fetchone()[0] > 0

    def is_admin_exists(self, username):
        self.cur.execute("SELECT COUNT(*) FROM admin WHERE username = %s", (username,))
        return self.cur.fetchone()[0] > 0

    def insert(self, id_laporan, periode, total_produksi, total_stok, tanggal_laporan, dibuat_oleh):
        sql = "INSERT INTO laporan(id_laporan, periode, total_produksi, total_stok, tanggal_laporan, dibuat_oleh) VALUES (%s,%s,%s,%s,%s,%s)"
        data = (id_laporan, periode, total_produksi, total_stok, tanggal_laporan, dibuat_oleh)
        try:
            self.cur.execute(sql, data)
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error inserting laporan: {e}")
            self.conn.rollback()
            return False

    def delete(self, id_laporan):
        sql = "DELETE FROM laporan WHERE id_laporan=%s"
        self.cur.execute(sql, (id_laporan,))
        self.conn.commit()
        return True

    def update(self, id_laporan, periode, total_produksi, total_stok, tanggal_laporan, dibuat_oleh):
        sql = """
        UPDATE laporan SET periode=%s, total_produksi=%s, total_stok=%s,
        tanggal_laporan=%s, dibuat_oleh=%s WHERE id_laporan=%s
        """
        data = (periode, total_produksi, total_stok, tanggal_laporan, dibuat_oleh, id_laporan)
        self.cur.execute(sql, data)
        self.conn.commit()
        return True

    def str_to_date(self, date_str):
        from PySide6.QtCore import QDate
        return QDate.fromString(date_str, "yyyy-MM-dd")
