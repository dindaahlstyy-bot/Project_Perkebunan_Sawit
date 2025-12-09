from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit, QPushButton, QTableWidget, QDateEdit
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_laporan import crud_laporan

class LaporanForm(QWidget):
    def __init__(self):
        super().__init__()

        # LOAD UI
        loader = QUiLoader()
        file = QFile("formLaporan.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()

        self.backend = crud_laporan()

        # MAP UI WIDGETS
        self.txtID = self.ui.findChild(QLineEdit, "EditLaporan")
        self.txtPeriode = self.ui.findChild(QLineEdit, "PeriodeEdit")
        self.txtTotal = self.ui.findChild(QLineEdit, "EditTotal")
        self.txtTotalStok = self.ui.findChild(QLineEdit, "EditTotalStok")
        self.txtTanggal = self.ui.findChild(QDateEdit, "EditTanggal")
        self.txtPembuat = self.ui.findChild(QLineEdit, "EditPembuat")

        self.btnSimpan = self.ui.findChild(QPushButton, "btnSimpan")
        self.btnEdit = self.ui.findChild(QPushButton, "btnEdit")
        self.btnHapus = self.ui.findChild(QPushButton, "btnHapus")
        self.txtSearch = self.ui.findChild(QLineEdit, "EditSearch")
        self.btnCari = self.ui.findChild(QPushButton, "btnCari")
        self.btnKembali = self.ui.findChild(QPushButton, "btnKembali")

        self.tbl = self.ui.findChild(QTableWidget, "tableWidget")

        # EVENTS
        self.btnSimpan.clicked.connect(self.simpan)
        self.btnEdit.clicked.connect(self.edit)
        self.btnHapus.clicked.connect(self.hapus)
        self.btnCari.clicked.connect(self.cari_data)
        self.btnKembali.clicked.connect(self.kembali_data)
        self.tbl.cellClicked.connect(self.pilih_data)

        self.ui.show()
        self.load_data()

    # ✅ LOAD DATA DARI BACKEND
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

    # ✅ PILIH ITEM DI TABEL → MASUK FORM
    def pilih_data(self, row, col):
        self.txtID.setText(self.tbl.item(row, 0).text())
        self.txtPeriode.setText(self.tbl.item(row, 1).text())
        self.txtTotal.setText(self.tbl.item(row, 2).text())
        self.txtTotalStok.setText(self.tbl.item(row, 3).text())
        self.txtTanggal.setDate(self.backend.str_to_date(self.tbl.item(row, 4).text()))
        self.txtPembuat.setText(self.tbl.item(row, 5).text())

    # ✅ SIMPAN DATA
    def simpan(self):
        idp = self.txtID.text().strip()
        periode = self.txtPeriode.text().strip()
        total = self.txtTotal.text().strip()
        totalstok = self.txtTotalStok.text().strip()
        tanggal = self.txtTanggal.date().toString("yyyy-MM-dd")
        pembuat = self.txtPembuat.text().strip()

        if idp == "" or periode == "" or total == "" or totalstok == "" or pembuat == "":
            QMessageBox.warning(self, "Peringatan", "Semua field wajib diisi!")
            return

        try:
            prod_val = int(total)
            stok_val = int(totalstok)
            if prod_val < 0 or stok_val < 0:
                QMessageBox.warning(self, "Peringatan", "Total produksi dan stok harus angka non-negatif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Total produksi dan stok harus angka!")
            return

        if self.backend.is_id_exists(idp):
            QMessageBox.warning(self, "Peringatan", "ID Laporan sudah ada!")
            return

        if not self.backend.is_admin_exists(pembuat):
            QMessageBox.warning(self, "Peringatan", "Username admin tidak ditemukan!")
            return

        if self.backend.insert(idp, periode, total, totalstok, tanggal, pembuat):
            QMessageBox.information(self, "Sukses", "Data disimpan")
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.warning(self, "Gagal", "Data gagal disimpan! Periksa koneksi database.")

    # ✅ EDIT DATA
    def edit(self):
        idp = self.txtID.text().strip()
        periode = self.txtPeriode.text().strip()
        total = self.txtTotal.text().strip()
        totalstok = self.txtTotalStok.text().strip()
        tanggal = self.txtTanggal.date().toString("yyyy-MM-dd")
        pembuat = self.txtPembuat.text().strip()

        if idp == "" or periode == "" or total == "" or totalstok == "" or pembuat == "":
            QMessageBox.warning(self, "Peringatan", "Semua field wajib diisi!")
            return

        try:
            prod_val = int(total)
            stok_val = int(totalstok)
            if prod_val < 0 or stok_val < 0:
                QMessageBox.warning(self, "Peringatan", "Total produksi dan stok harus angka non-negatif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Total produksi dan stok harus angka!")
            return

        if not self.backend.is_admin_exists(pembuat):
            QMessageBox.warning(self, "Peringatan", "Username admin tidak ditemukan!")
            return

        self.backend.update(idp, periode, total, totalstok, tanggal, pembuat)
        QMessageBox.information(self, "Sukses", "Data diupdate")
        self.load_data()
        self.clear_form()

    # ✅ HAPUS DATA
    def hapus(self):
        idp = self.txtID.text().strip()
        if idp == "":
            QMessageBox.warning(self, "Error", "Pilih data dulu!")
            return

        self.backend.delete(idp)
        QMessageBox.information(self, "Sukses", "Data terhapus")
        self.load_data()
        self.clear_form()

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

    # ✅ CLEAR FORM
    def clear_form(self):
        self.txtID.clear()
        self.txtPeriode.clear()
        self.txtTotal.clear()
        self.txtTotalStok.clear()
        self.txtPembuat.clear()
        self.txtSearch.clear()
        self.tbl.clearSelection()
