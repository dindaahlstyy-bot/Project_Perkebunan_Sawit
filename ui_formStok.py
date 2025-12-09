# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formStok.ui'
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
        Form.resize(757, 532)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 30, 511, 181))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iD_BahanBakuLabel = QLabel(self.formLayoutWidget)
        self.iD_BahanBakuLabel.setObjectName(u"iD_BahanBakuLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iD_BahanBakuLabel)

        self.EditStok = QLineEdit(self.formLayoutWidget)
        self.EditStok.setObjectName(u"EditStok")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditStok)

        self.iD_BahanBakuLabel_2 = QLabel(self.formLayoutWidget)
        self.iD_BahanBakuLabel_2.setObjectName(u"iD_BahanBakuLabel_2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.iD_BahanBakuLabel_2)

        self.EditBahan = QLineEdit(self.formLayoutWidget)
        self.EditBahan.setObjectName(u"EditBahan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.EditBahan)

        self.stokMasukLabel = QLabel(self.formLayoutWidget)
        self.stokMasukLabel.setObjectName(u"stokMasukLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.stokMasukLabel)

        self.EditStokMasuk = QLineEdit(self.formLayoutWidget)
        self.EditStokMasuk.setObjectName(u"EditStokMasuk")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditStokMasuk)

        self.stokKeluarLabel = QLabel(self.formLayoutWidget)
        self.stokKeluarLabel.setObjectName(u"stokKeluarLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.stokKeluarLabel)

        self.EditStokKeluar = QLineEdit(self.formLayoutWidget)
        self.EditStokKeluar.setObjectName(u"EditStokKeluar")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.EditStokKeluar)

        self.tanggalLabel = QLabel(self.formLayoutWidget)
        self.tanggalLabel.setObjectName(u"tanggalLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.tanggalLabel)

        self.EditTanggal = QDateEdit(self.formLayoutWidget)
        self.EditTanggal.setObjectName(u"EditTanggal")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.EditTanggal)

        self.keteranganLabel = QLabel(self.formLayoutWidget)
        self.keteranganLabel.setObjectName(u"keteranganLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.keteranganLabel)

        self.EditKeterangan = QLineEdit(self.formLayoutWidget)
        self.EditKeterangan.setObjectName(u"EditKeterangan")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.EditKeterangan)

        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(30, 230, 75, 24))
        self.pushButton_2 = QPushButton(Form)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(130, 230, 75, 24))
        self.pushButton_3 = QPushButton(Form)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(230, 230, 75, 24))
        self.pushButton_4 = QPushButton(Form)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setGeometry(QRect(330, 230, 75, 24))
        self.EditSearch = QLineEdit(Form)
        self.EditSearch.setObjectName(u"EditSearch")
        self.EditSearch.setGeometry(QRect(20, 280, 201, 20))
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(240, 280, 75, 24))
        self.btnKembali = QPushButton(Form)
        self.btnKembali.setObjectName(u"btnKembali")
        self.btnKembali.setGeometry(QRect(340, 280, 75, 24))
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
        self.tableWidget.setGeometry(QRect(10, 330, 601, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iD_BahanBakuLabel.setText(QCoreApplication.translate("Form", u"ID_Stok", None))
        self.iD_BahanBakuLabel_2.setText(QCoreApplication.translate("Form", u"ID_Bahan Baku", None))
        self.stokMasukLabel.setText(QCoreApplication.translate("Form", u"Stok Masuk", None))
        self.stokKeluarLabel.setText(QCoreApplication.translate("Form", u"Stok Keluar", None))
        self.tanggalLabel.setText(QCoreApplication.translate("Form", u"Tanggal", None))
        self.keteranganLabel.setText(QCoreApplication.translate("Form", u"Keterangan", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.pushButton_4.setText(QCoreApplication.translate("Form", u"LIHAT", None))
        self.EditSearch.setPlaceholderText(QCoreApplication.translate("Form", u"Cari berdasarkan ID Stok atau ID Bahan Baku", None))
        self.btnCari.setText(QCoreApplication.translate("Form", u"CARI", None))
        self.btnKembali.setText(QCoreApplication.translate("Form", u"KEMBALI", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Stok", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID_Bahan Baku", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Stok Masuk", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Stok Keluar", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Tanggal", None));
        ___qtablewidgetitem5 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Keterangan", None));
    # retranslateUi

