from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit, QPushButton, QTableWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_supplier import crud_supplier

class SupplierForm(QWidget):
    def __init__(self):
        super().__init__()

        # LOAD UI
        loader = QUiLoader()
        file = QFile("formSupplier.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()

        # Backend
        self.backend = crud_supplier()

        # Map Widget
        self.txtId = self.ui.findChild(QLineEdit, "EditSupplier")
        self.txtNama = self.ui.findChild(QLineEdit, "EditNama")
        self.txtAlamat = self.ui.findChild(QLineEdit, "EditAlamat")
        self.txtTelepon = self.ui.findChild(QLineEdit, "EditTelpon")

        self.btnSimpan = self.ui.findChild(QPushButton, "btnSimpan")
        self.btnEdit = self.ui.findChild(QPushButton, "btnEdit")
        self.btnHapus = self.ui.findChild(QPushButton, "btnHapus")
        self.txtSearch = self.ui.findChild(QLineEdit, "EditSearch")
        self.btnCari = self.ui.findChild(QPushButton, "btnCari")
        self.btnKembali = self.ui.findChild(QPushButton, "btnKembali")
        self.tbl = self.ui.findChild(QTableWidget, "tableWidget")

        # Event
        self.btnSimpan.clicked.connect(self.simpan)
        self.btnEdit.clicked.connect(self.edit)
        self.btnHapus.clicked.connect(self.hapus)
        self.btnCari.clicked.connect(self.cari_data)
        self.btnKembali.clicked.connect(self.kembali_data)
        self.tbl.cellClicked.connect(self.pilih_data)

        self.ui.show()
        self.load_data()

    # ---------------- LOAD DATA ----------------
    def load_data(self):
        data = self.backend.get_all()
        self.tbl.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tbl.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tbl.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(i, 2, QTableWidgetItem(str(row[2])))
            self.tbl.setItem(i, 3, QTableWidgetItem(str(row[3])))

    # ---------------- SIMPAN DATA ----------------
    def simpan(self):
        id = self.txtId.text().strip()
        nama = self.txtNama.text().strip()
        alamat = self.txtAlamat.text().strip()
        telepon = self.txtTelepon.text().strip()

        if id == "" or nama == "" or alamat == "" or telepon == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        if not telepon.isdigit() or len(telepon) < 10 or len(telepon) > 15:
            QMessageBox.warning(self, "Peringatan", "Telepon harus angka dan panjang 10-15 digit!")
            return

        if self.backend.is_id_exists(id):
            QMessageBox.warning(self, "Peringatan", "ID Supplier sudah ada!")
            return

        self.backend.insert(id, nama, alamat, telepon)
        QMessageBox.information(self, "Sukses", "Data supplier berhasil disimpan!")
        self.load_data()
        self.clear_form()

    # ---------------- EDIT DATA ----------------
    def edit(self):
        id = self.txtId.text().strip()
        nama = self.txtNama.text().strip()
        alamat = self.txtAlamat.text().strip()
        telepon = self.txtTelepon.text().strip()

        if id == "" or nama == "" or alamat == "" or telepon == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        if not telepon.isdigit() or len(telepon) < 10 or len(telepon) > 15:
            QMessageBox.warning(self, "Peringatan", "Telepon harus angka dan panjang 10-15 digit!")
            return

        self.backend.update(id, nama, alamat, telepon)
        QMessageBox.information(self, "Sukses", "Data supplier berhasil diupdate!")
        self.load_data()
        self.clear_form()

    # ---------------- HAPUS DATA ----------------
    def hapus(self):
        id = self.txtId.text().strip()
        if id == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return
        self.backend.delete(id)
        QMessageBox.information(self, "Sukses", "Data supplier berhasil dihapus!")
        self.load_data()
        self.clear_form()



    # ----------- PILIH DATA TABEL → ISI KE FORM ------------
    def pilih_data(self, row, col):
        self.txtId.setText(self.tbl.item(row, 0).text())
        self.txtNama.setText(self.tbl.item(row, 1).text())
        self.txtAlamat.setText(self.tbl.item(row, 2).text())
        self.txtTelepon.setText(self.tbl.item(row, 3).text())

    def cari_data(self):
        query = self.txtSearch.text().strip()
        if query == "":
            QMessageBox.warning(self, "Peringatan", "Masukkan kata kunci pencarian!")
            return
        data = self.backend.search(query)
        if not data:
            QMessageBox.information(self, "Info", "Data tidak ditemukan!")
            return
        self.tbl.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tbl.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tbl.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(i, 2, QTableWidgetItem(str(row[2])))
            self.tbl.setItem(i, 3, QTableWidgetItem(str(row[3])))

    def kembali_data(self):
        self.txtSearch.clear()
        self.load_data()

    # ---------------- CLEAR FORM ----------------
    def clear_form(self):
        self.txtId.clear()
        self.txtNama.clear()
        self.txtAlamat.clear()
        self.txtTelepon.clear()
        self.txtSearch.clear()
        self.tbl.clearSelection()
