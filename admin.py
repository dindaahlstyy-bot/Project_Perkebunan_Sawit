from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit, QPushButton, QTableWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_admin import crud_admin  # atau sesuaikan

class AdminForm(QWidget):
    def __init__(self):
        super().__init__()

        # LOAD UI
        loader = QUiLoader()
        file = QFile("formAdmin.ui")  # pastikan nama file ini benar
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()

        # === MAP WIDGET SESUAI DENGAN NAMA DI UI ===
        self.txtId = self.ui.findChild(QLineEdit, "EditIdAdmin")
        self.txtUsername = self.ui.findChild(QLineEdit, "EditUsername")
        self.txtPassword = self.ui.findChild(QLineEdit, "EditPassword")

        self.btnSimpan = self.ui.findChild(QPushButton, "btnSimpan")
        self.btnEdit = self.ui.findChild(QPushButton, "btnubah")
        self.btnHapus = self.ui.findChild(QPushButton, "btnhapus")

        self.txtSearch = self.ui.findChild(QLineEdit, "EditSearch")
        self.btnCari = self.ui.findChild(QPushButton, "btnCari")
        self.btnKembali = self.ui.findChild(QPushButton, "btnKembali")

        self.tbl = self.ui.findChild(QTableWidget, "tableWidget")

        # === EVENT HANDLER ===
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnCari.clicked.connect(self.cari_data)
        self.btnKembali.clicked.connect(self.kembali_data)

        self.tbl.cellClicked.connect(self.pilih_data)

        self.ui.show()
        self.load_data()

    # ---------------- SIMPAN DATA ----------------
    def simpan_data(self):
        id_admin = self.txtId.text().strip()
        username = self.txtUsername.text().strip()
        password = self.txtPassword.text().strip()

        if id_admin == "" or username == "" or password == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        if len(username) < 3:
            QMessageBox.warning(self, "Peringatan", "Username minimal 3 karakter!")
            return

        if len(password) < 6:
            QMessageBox.warning(self, "Peringatan", "Password minimal 6 karakter!")
            return

        backend = crud_admin()
        if backend.is_id_exists(id_admin):
            QMessageBox.warning(self, "Peringatan", "ID Admin sudah ada!")
            return

        # contoh pemanggilan backend
        if backend.insert(id_admin, username, password):
            QMessageBox.information(self, "Sukses", "Data admin berhasil disimpan!")
            self.clear_form()
        else:
            QMessageBox.warning(self, "Gagal", "Data gagal disimpan! Periksa koneksi database.")

    def edit_data(self):
        id_admin = self.txtId.text().strip()
        username = self.txtUsername.text().strip()
        password = self.txtPassword.text().strip()

        if id_admin == "" or username == "" or password == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        if len(username) < 3:
            QMessageBox.warning(self, "Peringatan", "Username minimal 3 karakter!")
            return

        if len(password) < 6:
            QMessageBox.warning(self, "Peringatan", "Password minimal 6 karakter!")
            return

        crud_admin().update(id_admin, username, password)
        QMessageBox.information(self, "Sukses", "Data admin berhasil diperbarui!")
        self.clear_form()

    def hapus_data(self):
        id_admin = self.txtId.text().strip()
        if id_admin == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return
        crud_admin().delete(id_admin)
        QMessageBox.information(self, "Sukses", "Data admin berhasil dihapus!")
        self.clear_form()



    def pilih_data(self, row, col):
        self.txtId.setText(self.tbl.item(row, 0).text())
        self.txtUsername.setText(self.tbl.item(row, 1).text())
        self.txtPassword.setText(self.tbl.item(row, 2).text())

    def cari_data(self):
        query = self.txtSearch.text().strip()
        if query == "":
            QMessageBox.warning(self, "Peringatan", "Masukkan kata kunci pencarian!")
            return
        data = crud_admin().search(query)
        if not data:
            QMessageBox.information(self, "Info", "Data tidak ditemukan!")
            return
        self.tbl.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tbl.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tbl.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(i, 2, QTableWidgetItem(str(row[2])))

    def kembali_data(self):
        self.txtSearch.clear()
        self.load_data()

    def clear_form(self):
        self.txtId.clear()
        self.txtUsername.clear()
        self.txtPassword.clear()
        self.txtSearch.clear()
        self.load_data()

    def load_data(self):
        data = crud_admin().get_all()
        self.tbl.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tbl.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tbl.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(i, 2, QTableWidgetItem(str(row[2])))
