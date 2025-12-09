from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem, QLineEdit, QPushButton, QTableWidget
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_bahanbaku import crud_bahanbaku  # backend

class BahanBakuForm(QWidget):
    def __init__(self):
        super().__init__()

        # LOAD UI
        loader = QUiLoader()
        file = QFile("formBahanBaku.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()

        self.backend = crud_bahanbaku()

        # MAP WIDGET
        self.txtId = self.ui.findChild(QLineEdit, "EditBahan")
        self.txtNama = self.ui.findChild(QLineEdit, "EditNamaBahan")
        self.txtStok = self.ui.findChild(QLineEdit, "EditStok")
        self.txtSatuan = self.ui.findChild(QLineEdit, "EditSatuan")
        self.txtSupplier = self.ui.findChild(QLineEdit, "EditSupplier")

        self.btnSimpan = self.ui.findChild(QPushButton, "btnSimpan")
        self.btnEdit = self.ui.findChild(QPushButton, "btnEdit")
        self.btnHapus = self.ui.findChild(QPushButton, "btnHapus")
        self.txtSearch = self.ui.findChild(QLineEdit, "EditSearch")
        self.btnCari = self.ui.findChild(QPushButton, "btnCari")
        self.btnKembali = self.ui.findChild(QPushButton, "btnKembali")

        self.tbl = self.ui.findChild(QTableWidget, "tableWidget")

        # EVENT BUTTONS
        self.btnSimpan.clicked.connect(self.simpan)
        self.btnEdit.clicked.connect(self.edit)
        self.btnHapus.clicked.connect(self.hapus)
        self.btnCari.clicked.connect(self.cari_data)
        self.btnKembali.clicked.connect(self.kembali_data)
        self.tbl.cellClicked.connect(self.pilih_data)

        self.ui.show()
        self.load_data()

    # ✅ AMBIL DATA DATABASE → TABEL
    def load_data(self):
        data = self.backend.get_all()
        self.tbl.setRowCount(len(data))
        for i, row in enumerate(data):
            self.tbl.setItem(i, 0, QTableWidgetItem(str(row[0])))
            self.tbl.setItem(i, 1, QTableWidgetItem(str(row[1])))
            self.tbl.setItem(i, 2, QTableWidgetItem(str(row[2])))
            self.tbl.setItem(i, 3, QTableWidgetItem(str(row[3])))
            self.tbl.setItem(i, 4, QTableWidgetItem(str(row[4])))

    # ✅ PILIH ROW TABEL → ISI FORM
    def pilih_data(self, row, col):
        self.txtId.setText(self.tbl.item(row, 0).text())
        self.txtNama.setText(self.tbl.item(row, 1).text())
        self.txtStok.setText(self.tbl.item(row, 2).text())
        self.txtSatuan.setText(self.tbl.item(row, 3).text())
        self.txtSupplier.setText(self.tbl.item(row, 4).text())

    # ✅ SIMPAN DATA
    def simpan(self):
        id = self.txtId.text().strip()
        nama = self.txtNama.text().strip()
        stok = self.txtStok.text().strip()
        satuan = self.txtSatuan.text().strip()
        sup = self.txtSupplier.text().strip()

        if id == "" or nama == "" or stok == "" or satuan == "" or sup == "":
            QMessageBox.warning(self, "Peringatan", "Semua data harus diisi!")
            return

        try:
            stok_val = int(stok)
            if stok_val < 0:
                QMessageBox.warning(self, "Peringatan", "Stok harus angka positif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Stok harus angka!")
            return

        if self.backend.is_id_exists(id):
            QMessageBox.warning(self, "Peringatan", "ID Bahan Baku sudah ada!")
            return

        if not self.backend.is_supplier_exists(sup):
            QMessageBox.warning(self, "Peringatan", "ID Supplier tidak ditemukan!")
            return

        if self.backend.insert(id, nama, stok, satuan, sup):
            QMessageBox.information(self, "Sukses", "Data berhasil disimpan!")
            self.load_data()
            self.clear_form()
        else:
            QMessageBox.warning(self, "Gagal", "Data gagal disimpan! Periksa koneksi database.")

    # ✅ EDIT DATA
    def edit(self):
        id = self.txtId.text().strip()
        nama = self.txtNama.text().strip()
        stok = self.txtStok.text().strip()
        satuan = self.txtSatuan.text().strip()
        sup = self.txtSupplier.text().strip()

        if id == "" or nama == "" or stok == "" or satuan == "" or sup == "":
            QMessageBox.warning(self, "Peringatan", "Semua data harus diisi!")
            return

        try:
            stok_val = int(stok)
            if stok_val < 0:
                QMessageBox.warning(self, "Peringatan", "Stok harus angka positif!")
                return
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Stok harus angka!")
            return

        if not self.backend.is_supplier_exists(sup):
            QMessageBox.warning(self, "Peringatan", "ID Supplier tidak ditemukan!")
            return

        self.backend.update(id, nama, stok, satuan, sup)
        QMessageBox.information(self, "Sukses", "Data berhasil diupdate!")
        self.load_data()
        self.clear_form()

    # ✅ HAPUS DATA
    def hapus(self):
        id = self.txtId.text().strip()
        if id == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return
        self.backend.delete(id)
        QMessageBox.information(self, "Sukses", "Data terhapus!")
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

    def kembali_data(self):
        self.txtSearch.clear()
        self.load_data()

    # ✅ CLEAR FORM
    def clear_form(self):
        self.txtId.clear()
        self.txtNama.clear()
        self.txtStok.clear()
        self.txtSatuan.clear()
        self.txtSupplier.clear()
        self.txtSearch.clear()
        self.tbl.clearSelection()
