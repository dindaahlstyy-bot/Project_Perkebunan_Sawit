# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formLaporan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDateEdit, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(765, 592)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 40, 601, 171))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iD_LaporanLabel = QLabel(self.formLayoutWidget)
        self.iD_LaporanLabel.setObjectName(u"iD_LaporanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iD_LaporanLabel)

        self.EditLaporan = QLineEdit(self.formLayoutWidget)
        self.EditLaporan.setObjectName(u"EditLaporan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditLaporan)

        self.periodeLabel = QLabel(self.formLayoutWidget)
        self.periodeLabel.setObjectName(u"periodeLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.periodeLabel)

        self.PeriodeEdit = QLineEdit(self.formLayoutWidget)
        self.PeriodeEdit.setObjectName(u"PeriodeEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.PeriodeEdit)

        self.totalProduksiLabel = QLabel(self.formLayoutWidget)
        self.totalProduksiLabel.setObjectName(u"totalProduksiLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.totalProduksiLabel)

        self.EditTotal = QLineEdit(self.formLayoutWidget)
        self.EditTotal.setObjectName(u"EditTotal")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditTotal)

        self.totalStokLabel = QLabel(self.formLayoutWidget)
        self.totalStokLabel.setObjectName(u"totalStokLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.totalStokLabel)

        self.EditTotalStok = QLineEdit(self.formLayoutWidget)
        self.EditTotalStok.setObjectName(u"EditTotalStok")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.EditTotalStok)

        self.tanggalLaporanLabel = QLabel(self.formLayoutWidget)
        self.tanggalLaporanLabel.setObjectName(u"tanggalLaporanLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.tanggalLaporanLabel)

        self.EditTanggal = QDateEdit(self.formLayoutWidget)
        self.EditTanggal.setObjectName(u"EditTanggal")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.EditTanggal)

        self.dibuatOlehLabel = QLabel(self.formLayoutWidget)
        self.dibuatOlehLabel.setObjectName(u"dibuatOlehLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.dibuatOlehLabel)

        self.EditPembuat = QLineEdit(self.formLayoutWidget)
        self.EditPembuat.setObjectName(u"EditPembuat")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.EditPembuat)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 240, 75, 24))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(190, 240, 75, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(310, 240, 75, 24))
        self.btnLihat = QPushButton(Form)
        self.btnLihat.setObjectName(u"btnLihat")
        self.btnLihat.setGeometry(QRect(440, 240, 75, 24))
        self.EditSearch = QLineEdit(Form)
        self.EditSearch.setObjectName(u"EditSearch")
        self.EditSearch.setGeometry(QRect(20, 310, 201, 20))
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(240, 310, 75, 24))
        self.btnKembali = QPushButton(Form)
        self.btnKembali.setObjectName(u"btnKembali")
        self.btnKembali.setGeometry(QRect(340, 310, 75, 24))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 6):
            self.tableWidget.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(20, 370, 601, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iD_LaporanLabel.setText(QCoreApplication.translate("Form", u"ID_Laporan", None))
        self.periodeLabel.setText(QCoreApplication.translate("Form", u"Periode", None))
        self.totalProduksiLabel.setText(QCoreApplication.translate("Form", u"Total Produksi", None))
        self.totalStokLabel.setText(QCoreApplication.translate("Form", u"Total Stok", None))
        self.tanggalLaporanLabel.setText(QCoreApplication.translate("Form", u"Tanggal Laporan", None))
        self.dibuatOlehLabel.setText(QCoreApplication.translate("Form", u"Dibuat Oleh", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.btnLihat.setText(QCoreApplication.translate("Form", u"LIHAT", None))
        self.EditSearch.setPlaceholderText(QCoreApplication.translate("Form", u"Cari berdasarkan ID Laporan atau Periode", None))
        self.btnCari.setText(QCoreApplication.translate("Form", u"CARI", None))
        self.btnKembali.setText(QCoreApplication.translate("Form", u"KEMBALI", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Laporan", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Periode", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Total Produksi", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Total Stok", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Tanggal Laporan", None));
        ___qtablewidgetitem5 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Dibuat Oleh", None));
    # retranslateUi

