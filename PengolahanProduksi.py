from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit, QPushButton, QTableWidget, QDateEdit
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_pengolahanproduksi import crud_pengolahanproduksi


class ProduksiForm(QWidget):
    def __init__(self):
        super().__init__()

        # Load UI
        loader = QUiLoader()
        ui_file = QFile("formPengolahanProduksi.ui")
        ui_file.open(QFile.ReadOnly)
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Backend
        self.backend = crud_pengolahanproduksi()

        # Mapping widget
        self.txtID = self.ui.findChild(QLineEdit, "EditProduksi")
        self.txtKode = self.ui.findChild(QLineEdit, "EditKode")
        self.txtBahan = self.ui.findChild(QLineEdit, "EditBahan")
        self.txtJumlah = self.ui.findChild(QLineEdit, "EditJumlah")
        self.txtTanggal = self.ui.findChild(QDateEdit, "EditTanggal")
        self.txtStatus = self.ui.findChild(QLineEdit, "EditStatus")

        self.btnSimpan = self.ui.findChild(QPushButton, "btnSimpan")
        self.btnEdit = self.ui.findChild(QPushButton, "btnEdit")
        self.btnHapus = self.ui.findChild(QPushButton, "btnHapus")
        self.txtSearch = self.ui.findChild(QLineEdit, "EditSearch")
        self.btnCari = self.ui.findChild(QPushButton, "btnCari")
        self.btnKembali = self.ui.findChild(QPushButton, "btnKembali")

        self.tbl = self.ui.findChild(QTableWidget, "tableWidget")

        # Events
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnCari.clicked.connect(self.cari_data)
        self.btnKembali.clicked.connect(self.kembali_data)
        self.tbl.cellClicked.connect(self.pilih_data)

        self.ui.show()
        self.load_data()

    def simpan_data(self):
        idp = self.txtID.text().strip()
        kode = self.txtKode.text().strip()
        bahan = self.txtBahan.text().strip()
        jumlah = self.txtJumlah.text().strip()
        tanggal = self.txtTanggal.date().toString("yyyy-MM-dd")
        status = self.txtStatus.text().strip()

        if idp == "" or kode == "" or bahan == "" or jumlah == "":
            QMessageBox.warning(self, "Error", "Isi semua data!")
            return

        try:
            jumlah_val = int(jumlah)
            if jumlah_val <= 0:
                QMessageBox.warning(self, "Peringatan", "Jumlah harus angka positif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Jumlah harus angka!")
            return

        if self.backend.is_id_exists(idp):
            QMessageBox.warning(self, "Peringatan", "ID Pengolahan sudah ada!")
            return

        if not self.backend.is_bahan_exists(bahan):
            QMessageBox.warning(self, "Peringatan", "ID Bahan tidak ditemukan!")
            return

        if self.backend.insert(idp, kode, bahan, jumlah, tanggal, status):
            QMessageBox.information(self, "Sukses", "Data Tersimpan!")
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.warning(self, "Gagal", "Data gagal disimpan! Periksa koneksi database.")

    def edit_data(self):
        idp = self.txtID.text().strip()
        kode = self.txtKode.text().strip()
        bahan = self.txtBahan.text().strip()
        jumlah = self.txtJumlah.text().strip()
        tanggal = self.txtTanggal.date().toString("yyyy-MM-dd")
        status = self.txtStatus.text().strip()

        if idp == "" or kode == "" or bahan == "" or jumlah == "":
            QMessageBox.warning(self, "Error", "Isi semua data!")
            return

        try:
            jumlah_val = int(jumlah)
            if jumlah_val <= 0:
                QMessageBox.warning(self, "Peringatan", "Jumlah harus angka positif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Jumlah harus angka!")
            return

        if not self.backend.is_bahan_exists(bahan):
            QMessageBox.warning(self, "Peringatan", "ID Bahan tidak ditemukan!")
            return

        self.backend.update(idp, kode, bahan, jumlah, tanggal, status)
        QMessageBox.information(self, "Sukses", "Data diperbarui!")
        self.load_data()
        self.clear_form()

    def hapus_data(self):
        idp = self.txtID.text().strip()
        if idp == "":
            QMessageBox.warning(self, "Error", "Pilih data dulu!")
            return

        self.backend.delete(idp)
        QMessageBox.information(self, "Sukses", "Data terhapus!")
        self.load_data()
        self.clear_form()

    def lihat_data(self):
        self.load_data()

    def load_data(self):
        data = self.backend.get_all()
        self.tbl.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tbl.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tbl.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(i, 2, QTableWidgetItem(str(row[2])))
            self.tbl.setItem(i, 3, QTableWidgetItem(str(row[3])))
            self.tbl.setItem(i, 4, QTableWidgetItem(str(row[4])))
            self.tbl.setItem(i, 5, QTableWidgetItem(str(row[5])))

    def pilih_data(self, row, col):
        self.txtID.setText(self.tbl.item(row, 0).text())
        self.txtKode.setText(self.tbl.item(row, 1).text())
        self.txtBahan.setText(self.tbl.item(row, 2).text())
        self.txtJumlah.setText(self.tbl.item(row, 3).text())
        # Assuming tanggal is in yyyy-MM-dd format
        from PySide6.QtCore import QDate
        date = QDate.fromString(self.tbl.item(row, 4).text(), "yyyy-MM-dd")
        self.txtTanggal.setDate(date)
        self.txtStatus.setText(self.tbl.item(row, 5).text())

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
            self.tbl.setItem(i, 4, QTableWidgetItem(str(row[4])))
            self.tbl.setItem(i, 5, QTableWidgetItem(str(row[5])))

    def kembali_data(self):
        self.txtSearch.clear()
        self.load_data()

    def clear_form(self):
        self.txtID.clear()
        self.txtKode.clear()
        self.txtBahan.clear()
        self.txtJumlah.clear()
        self.txtTanggal.clear()
        self.txtStatus.clear()
        self.txtSearch.clear()
