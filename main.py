import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtGui import QAction
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtPrintSupport import QPrinter, QPrintDialog
from PySide6.QtGui import QTextDocument

# Import file form
from admin import AdminForm
from Supplier import SupplierForm
from BahanBaku import BahanBakuForm
from Stok import StokForm
from PengolahanProduksi import ProduksiForm
from Laporan import LaporanForm



class MainMenu(QMainWindow):
    def __init__(self):
        super().__init__()

        # Load UI main menu
        loader = QUiLoader()
        ui_file = QFile("main.ui")
        ui_file.open(QFile.ReadOnly)
        self.ui = loader.load(ui_file, self)
        ui_file.close()

        # Hubungkan menu bar action ke fungsi
        self.ui.actionData_Admin.triggered.connect(self.open_admin)
        self.ui.actionData_Supplier.triggered.connect(self.open_supplier)
        self.ui.actionData_Bahan_Baku.triggered.connect(self.open_bahan_baku)
        self.ui.actionData_Stok.triggered.connect(self.open_stok)
        self.ui.actionData_Pengolahan_Produksi.triggered.connect(self.open_pengolahan)
        self.ui.actionData_Laporan.triggered.connect(self.open_laporan)

        # Add print action to menu bar
        self.print_action = QAction("Cetak Semua Data", self)
        self.print_action.triggered.connect(self.print_all_data)
        self.ui.menubar.addAction(self.print_action)

        self.ui.show()

    # === Functions Open Form === #
    def open_admin(self):
        self.F_admin = AdminForm()
        self.F_admin.show()

    def open_supplier(self):
        self.F_supplier = SupplierForm()
        self.F_supplier.show()

    def open_bahan_baku(self):
        self.F_bahanbaku = BahanBakuForm()
        self.F_bahanbaku.show()

    def open_stok(self):
        self.F_stok = StokForm()
        self.F_stok.show()

    def open_pengolahan(self):
        self.F_pengolahan = ProduksiForm()
        self.F_pengolahan.show()

    def open_laporan(self):
        self.F_laporan = LaporanForm()
        self.F_laporan.show()

    def print_all_data(self):
        # Collect data from all tables
        from crud_admin import crud_admin
        from crud_supplier import crud_supplier
        from crud_bahanbaku import crud_bahanbaku
        from crud_stok import crud_stok
        from crud_pengolahanproduksi import crud_pengolahanproduksi
        from crud_laporan import crud_laporan

        admin_data = crud_admin().get_all()
        supplier_data = crud_supplier().get_all()
        bahanbaku_data = crud_bahanbaku().get_all()
        stok_data = crud_stok().get_all()
        produksi_data = crud_pengolahanproduksi().get_all()
        laporan_data = crud_laporan().get_all()

        # Create HTML content with separate sections for each data type
        html_content = """
        <html>
        <head>
        <title>Laporan Semua Data Perkebunan</title>
        <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1 { text-align: center; margin-bottom: 30px; }
        .section { margin-bottom: 40px; page-break-inside: avoid; }
        .section h2 { border-bottom: 2px solid #333; padding-bottom: 5px; margin-bottom: 15px; }
        table { width: 100%; border-collapse: collapse; margin-bottom: 20px; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; font-size: 12px; }
        th { background-color: #f2f2f2; font-weight: bold; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        </style>
        </head>
        <body>
        <h1>Laporan Semua Data Perkebunan</h1>
        """

        # Admin Section
        if admin_data:
            html_content += """
            <div class="section">
            <h2>Data Admin</h2>
            <table>
            <tr>
            <th>ID Admin</th>
            <th>Username</th>
            <th>Password</th>
            </tr>
            """
            for row in admin_data:
                html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td></tr>"
            html_content += "</table></div>"

        # Supplier Section
        if supplier_data:
            html_content += """
            <div class="section">
            <h2>Data Supplier</h2>
            <table>
            <tr>
            <th>ID Supplier</th>
            <th>Nama Supplier</th>
            <th>Alamat</th>
            <th>Telepon</th>
            </tr>
            """
            for row in supplier_data:
                html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>"
            html_content += "</table></div>"

        # Bahan Baku Section
        if bahanbaku_data:
            html_content += """
            <div class="section">
            <h2>Data Bahan Baku</h2>
            <table>
            <tr>
            <th>ID Bahan Baku</th>
            <th>Nama Bahan Baku</th>
            <th>Stok</th>
            <th>Satuan</th>
            <th>ID Supplier</th>
            </tr>
            """
            for row in bahanbaku_data:
                html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td><td>{row[4]}</td></tr>"
            html_content += "</table></div>"

        # Stok Section
        if stok_data:
            html_content += """
            <div class="section">
            <h2>Data Stok</h2>
            <table>
            <tr>
            <th>ID Stok</th>
            <th>Nama Bahan</th>
            <th>Jumlah</th>
            <th>Harga</th>
            <th>Tanggal</th>
            <th>Keterangan</th>
            </tr>
            """
            for row in stok_data:
                html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td><td>{row[4]}</td><td>{row[5]}</td></tr>"
            html_content += "</table></div>"

        # Pengolahan Produksi Section
        if produksi_data:
            html_content += """
            <div class="section">
            <h2>Data Pengolahan Produksi</h2>
            <table>
            <tr>
            <th>ID Pengolahan</th>
            <th>Kode Produksi</th>
            <th>ID Bahan Baku</th>
            <th>Jumlah Produksi</th>
            <th>Tanggal Produksi</th>
            <th>Status</th>
            </tr>
            """
            for row in produksi_data:
                html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td><td>{row[4]}</td><td>{row[5]}</td></tr>"
            html_content += "</table></div>"

        # Laporan Section
        if laporan_data:
            html_content += """
            <div class="section">
            <h2>Data Laporan</h2>
            <table>
            <tr>
            <th>ID Laporan</th>
            <th>Periode</th>
            <th>Total Produksi</th>
            <th>Total Stok</th>
            <th>Tanggal Laporan</th>
            <th>Dibuat Oleh</th>
            </tr>
            """
            for row in laporan_data:
                html_content += f"<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td><td>{row[4]}</td><td>{row[5]}</td></tr>"
            html_content += "</table></div>"

        html_content += "</body></html>"

        # Print the document
        document = QTextDocument()
        document.setHtml(html_content)
        printer = QPrinter()
        dialog = QPrintDialog(printer, self)
        if dialog.exec():
            document.print_(printer)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainMenu()
    window.show()
    sys.exit(app.exec())
