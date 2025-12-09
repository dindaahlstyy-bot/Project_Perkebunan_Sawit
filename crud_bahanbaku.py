from koneksi import koneksi

class crud_bahanbaku:
    def __init__(self):
        self.conn = koneksi()
        self.cur = self.conn.cursor()

    def get_all(self):
        self.cur.execute("SELECT * FROM bahan_baku")
        return self.cur.fetchall()

    def search(self, query):
        sql = "SELECT * FROM bahan_baku WHERE id_bahan_baku LIKE %s OR nama_bahan_baku LIKE %s"
        self.cur.execute(sql, (f"%{query}%", f"%{query}%"))
        return self.cur.fetchall()

    def is_id_exists(self, id_bb):
        self.cur.execute("SELECT COUNT(*) FROM bahan_baku WHERE id_bahan_baku = %s", (id_bb,))
        return self.cur.fetchone()[0] > 0

    def is_supplier_exists(self, id_supplier):
        self.cur.execute("SELECT COUNT(*) FROM supplier WHERE id_supplier = %s", (id_supplier,))
        return self.cur.fetchone()[0] > 0

    def insert(self, id_bb, nama, stok, satuan, id_supplier):
        sql = "INSERT INTO bahan_baku(id_bahan_baku, nama_bahan_baku, stok, satuan, id_supplier) VALUES (%s, %s, %s, %s, %s)"
        try:
            self.cur.execute(sql, (id_bb, nama, stok, satuan, id_supplier))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error inserting bahan baku: {e}")
            self.conn.rollback()
            return False

    def update(self, id_bb, nama, stok, satuan, id_supplier):
        sql = """
        UPDATE bahan_baku SET nama_bahan_baku=%s, stok=%s, satuan=%s,
        id_supplier=%s WHERE id_bahan_baku=%s
        """
        self.cur.execute(sql, (nama, stok, satuan, id_supplier, id_bb))
        self.conn.commit()
        return True

    def delete(self, id_bb):
        sql = "DELETE FROM bahan_baku WHERE id_bahan_baku=%s"
        self.cur.execute(sql, (id_bb,))
        self.conn.commit()
        return True
