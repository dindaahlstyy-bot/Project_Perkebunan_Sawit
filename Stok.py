from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit, QPushButton, QTableWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_stok import crud_stok

class StokForm(QWidget):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        ui_file = QFile("formStok.ui")
        ui_file.open(QFile.ReadOnly)
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Backend
        self.backend = crud_stok()

        # Map widget
        self.txtKode = self.ui.findChild(QLineEdit, "EditStok")
        self.txtNama = self.ui.findChild(QLineEdit, "EditBahan")
        self.txtJumlah = self.ui.findChild(QLineEdit, "EditStokMasuk")
        self.txtHarga = self.ui.findChild(QLineEdit, "EditStokKeluar")
        self.txtTanggal = self.ui.findChild(QWidget, "EditTanggal")
        self.txtKeterangan = self.ui.findChild(QLineEdit, "EditKeterangan")

        self.btnSimpan = self.ui.findChild(QPushButton, "pushButton")
        self.btnHapus = self.ui.findChild(QPushButton, "pushButton_3")
        self.btnClear = self.ui.findChild(QPushButton, "pushButton_2")
        self.txtSearch = self.ui.findChild(QLineEdit, "EditSearch")
        self.btnCari = self.ui.findChild(QPushButton, "btnCari")
        self.btnKembali = self.ui.findChild(QPushButton, "btnKembali")

        self.tblStok = self.ui.findChild(QTableWidget, "tableWidget")

        # Event button
        self.btnSimpan.clicked.connect(self.simpan)
        self.btnHapus.clicked.connect(self.hapus)
        self.btnClear.clicked.connect(self.clear_form)
        self.btnCari.clicked.connect(self.cari_data)
        self.btnKembali.clicked.connect(self.kembali_data)
        self.tblStok.cellClicked.connect(self.pilih_data)

        # Load default data
        self.load_data()
        self.autonumber()

        self.ui.show()

    # ---------------- LOAD DATA ----------------
    def load_data(self):
        data = self.backend.get_all()
        self.tblStok.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tblStok.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tblStok.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tblStok.setItem(i, 2, QTableWidgetItem(str(row[2])))
            self.tblStok.setItem(i, 3, QTableWidgetItem(str(row[3])))
            self.tblStok.setItem(i, 4, QTableWidgetItem(str(row[4])))
            self.tblStok.setItem(i, 5, QTableWidgetItem(str(row[5])))

    # ----------- AUTO NUMBER KODE BARANG -----------
    def autonumber(self):
        # Since id_stok is auto-increment, no need to generate kode
        self.txtKode.setText("")
        self.txtKode.setEnabled(False)

    # ---------------- SIMPAN DATA ----------------
    def simpan(self):
        k = self.txtKode.text()
        nama_barang = self.txtNama.text().strip()
        jumlah = self.txtJumlah.text().strip()
        harga = self.txtHarga.text().strip()

        if nama_barang == "" or jumlah == "" or harga == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        try:
            jumlah_val = int(jumlah)
            harga_val = int(harga)
            if jumlah_val <= 0 or harga_val <= 0:
                QMessageBox.warning(self, "Peringatan", "Jumlah dan harga harus angka positif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Jumlah dan harga harus angka!")
            return

        if not self.backend.is_bahan_exists(nama_barang):
            QMessageBox.warning(self, "Peringatan", "Nama bahan tidak ditemukan di bahan baku!")
            return

        if self.backend.save(k, nama_barang, jumlah, harga):
            QMessageBox.information(self, "Sukses", "Data stok berhasil disimpan!")
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.warning(self, "Gagal", "Data gagal disimpan! Periksa koneksi database.")

    # ---------------- HAPUS DATA ----------------
    def hapus(self):
        k = self.txtKode.text()
        if k == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data dulu!")
            return

        self.backend.delete(k)
        QMessageBox.information(self, "Sukses", "Data terhapus!")

        self.load_data()
        self.clear_form()

    # ------- PILIH DATA dari Tabel --------------
    def pilih_data(self, row, col):
        self.txtKode.setText(self.tblStok.item(row, 0).text())
        self.txtNama.setText(self.tblStok.item(row, 1).text())
        self.txtJumlah.setText(self.tblStok.item(row, 2).text())
        self.txtHarga.setText(self.tblStok.item(row, 3).text())
        # Tanggal and keterangan not editable in form, but can be displayed

    def cari_data(self):
        query = self.txtSearch.text().strip()
        if query == "":
            QMessageBox.warning(self, "Peringatan", "Masukkan kata kunci pencarian!")
            return
        data = self.backend.search(query)
        if not data:
            QMessageBox.information(self, "Info", "Data tidak ditemukan!")
            return
        self.tblStok.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tblStok.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tblStok.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tblStok.setItem(i, 2, QTableWidgetItem(str(row[2])))
            self.tblStok.setItem(i, 3, QTableWidgetItem(str(row[3])))
            self.tblStok.setItem(i, 4, QTableWidgetItem(str(row[4])))
            self.tblStok.setItem(i, 5, QTableWidgetItem(str(row[5])))

    def kembali_data(self):
        self.txtSearch.clear()
        self.load_data()

    # ---------------- CLEAR FORM ----------------
    def clear_form(self):
        self.txtNama.setText("")
        self.txtJumlah.setText("")
        self.txtHarga.setText("")
        self.txtSearch.clear()
        self.tblStok.clearSelection()
        self.autonumber()
