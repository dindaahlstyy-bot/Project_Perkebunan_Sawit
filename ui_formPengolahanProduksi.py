# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formPengolahanProduksi.ui'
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
        Form.resize(797, 581)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 30, 711, 171))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iD_PengolahanLabel = QLabel(self.formLayoutWidget)
        self.iD_PengolahanLabel.setObjectName(u"iD_PengolahanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iD_PengolahanLabel)

        self.EditProduksi = QLineEdit(self.formLayoutWidget)
        self.EditProduksi.setObjectName(u"EditProduksi")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditProduksi)

        self.kodeProduksiLabel = QLabel(self.formLayoutWidget)
        self.kodeProduksiLabel.setObjectName(u"kodeProduksiLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.kodeProduksiLabel)

        self.EditKode = QLineEdit(self.formLayoutWidget)
        self.EditKode.setObjectName(u"EditKode")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.EditKode)

        self.iD_BahanBakuLabel = QLabel(self.formLayoutWidget)
        self.iD_BahanBakuLabel.setObjectName(u"iD_BahanBakuLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.iD_BahanBakuLabel)

        self.EditBahan = QLineEdit(self.formLayoutWidget)
        self.EditBahan.setObjectName(u"EditBahan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditBahan)

        self.jumlahProduksiLabel = QLabel(self.formLayoutWidget)
        self.jumlahProduksiLabel.setObjectName(u"jumlahProduksiLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.jumlahProduksiLabel)

        self.EditJumlah = QLineEdit(self.formLayoutWidget)
        self.EditJumlah.setObjectName(u"EditJumlah")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.EditJumlah)

        self.tanggalLabel = QLabel(self.formLayoutWidget)
        self.tanggalLabel.setObjectName(u"tanggalLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.tanggalLabel)

        self.EditTanggal = QDateEdit(self.formLayoutWidget)
        self.EditTanggal.setObjectName(u"EditTanggal")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.EditTanggal)

        self.statusLabel = QLabel(self.formLayoutWidget)
        self.statusLabel.setObjectName(u"statusLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.statusLabel)

        self.EditStatus = QLineEdit(self.formLayoutWidget)
        self.EditStatus.setObjectName(u"EditStatus")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.EditStatus)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(64, 230, 111, 24))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(260, 230, 101, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(430, 230, 101, 24))
        self.btnLihat = QPushButton(Form)
        self.btnLihat.setObjectName(u"btnLihat")
        self.btnLihat.setGeometry(QRect(604, 230, 91, 24))
        self.EditSearch = QLineEdit(Form)
        self.EditSearch.setObjectName(u"EditSearch")
        self.EditSearch.setGeometry(QRect(30, 290, 201, 20))
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(260, 290, 75, 24))
        self.btnKembali = QPushButton(Form)
        self.btnKembali.setObjectName(u"btnKembali")
        self.btnKembali.setGeometry(QRect(360, 290, 75, 24))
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
        self.tableWidget.setGeometry(QRect(30, 330, 601, 241))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iD_PengolahanLabel.setText(QCoreApplication.translate("Form", u"ID_Pengolahan ", None))
        self.kodeProduksiLabel.setText(QCoreApplication.translate("Form", u"Kode Produksi", None))
        self.iD_BahanBakuLabel.setText(QCoreApplication.translate("Form", u"ID_Bahan Baku", None))
        self.jumlahProduksiLabel.setText(QCoreApplication.translate("Form", u"Jumlah Produksi", None))
        self.tanggalLabel.setText(QCoreApplication.translate("Form", u"Tanggal", None))
        self.statusLabel.setText(QCoreApplication.translate("Form", u"Status", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.btnLihat.setText(QCoreApplication.translate("Form", u"LIHAT", None))
        self.EditSearch.setPlaceholderText(QCoreApplication.translate("Form", u"Cari berdasarkan ID Pengolahan atau Kode Produksi", None))
        self.btnCari.setText(QCoreApplication.translate("Form", u"CARI", None))
        self.btnKembali.setText(QCoreApplication.translate("Form", u"KEMBALI", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Pengolahan", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Kode Produksi", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"ID_Bahan Baku", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Jumlah Produksi", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Tanggal", None));
        ___qtablewidgetitem5 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Status", None));
    # retranslateUi

