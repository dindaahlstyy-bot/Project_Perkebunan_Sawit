from koneksi import koneksi

class crud_admin:
    def __init__(self):
        self.conn = koneksi()
        self.cur = self.conn.cursor()

    def get_all(self):
        self.cur.execute("SELECT * FROM admin")
        return self.cur.fetchall()

    def search(self, query):
        sql = "SELECT * FROM admin WHERE id_admin LIKE %s OR username LIKE %s"
        self.cur.execute(sql, (f"%{query}%", f"%{query}%"))
        return self.cur.fetchall()

    def is_id_exists(self, id_admin):
        self.cur.execute("SELECT COUNT(*) FROM admin WHERE id_admin = %s", (id_admin,))
        return self.cur.fetchone()[0] > 0

    def insert(self, id_admin, username, password):
        sql = "INSERT INTO admin(id_admin, username, password) VALUES (%s, %s, %s)"
        try:
            self.cur.execute(sql, (id_admin, username, password))
            self.conn.commit()
            return True
        except Exception as e:
            print(f"Error inserting admin: {e}")
            self.conn.rollback()
            return False

    def update(self, id_admin, username, password):
        sql = "UPDATE admin SET username=%s, password=%s WHERE id_admin=%s"
        self.cur.execute(sql, (username, password, id_admin))
        self.conn.commit()
        return True

    def delete(self, id_admin):
        sql = "DELETE FROM admin WHERE id_admin=%s"
        self.cur.execute(sql, (id_admin,))
        self.conn.commit()
        return True
