from koneksi import koneksi

class crud_supplier:
    def __init__(self):
        self.conn = koneksi()
        self.cur = self.conn.cursor()

    def get_all(self):
        self.cur.execute("SELECT * FROM supplier")
        return self.cur.fetchall()

    def search(self, query):
        sql = "SELECT * FROM supplier WHERE id_supplier LIKE %s OR nama_supplier LIKE %s"
        self.cur.execute(sql, (f"%{query}%", f"%{query}%"))
        return self.cur.fetchall()

    def is_id_exists(self, id_supplier):
        self.cur.execute("SELECT COUNT(*) FROM supplier WHERE id_supplier = %s", (id_supplier,))
        return self.cur.fetchone()[0] > 0

    def insert(self, id_supplier, nama, alamat, telepon):
        sql = "INSERT INTO supplier(id_supplier, nama_supplier, alamat, telepon) VALUES (%s, %s, %s, %s)"
        self.cur.execute(sql, (id_supplier, nama, alamat, telepon))
        self.conn.commit()
        return True

    def update(self, id_supplier, nama, alamat, telepon):
        sql = """
        UPDATE supplier SET nama_supplier=%s, alamat=%s, telepon=%s
        WHERE id_supplier=%s
        """
        self.cur.execute(sql, (nama, alamat, telepon, id_supplier))
        self.conn.commit()
        return True

    def delete(self, id_supplier):
        sql = "DELETE FROM supplier WHERE id_supplier=%s"
        self.cur.execute(sql, (id_supplier,))
        self.conn.commit()
        return True
