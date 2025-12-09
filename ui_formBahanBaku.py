# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formBahanBaku.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(678, 541)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 10, 441, 141))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iD_BahanBakuLabel = QLabel(self.formLayoutWidget)
        self.iD_BahanBakuLabel.setObjectName(u"iD_BahanBakuLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iD_BahanBakuLabel)

        self.EditBahan = QLineEdit(self.formLayoutWidget)
        self.EditBahan.setObjectName(u"EditBahan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditBahan)

        self.namaBahanBakuLabel = QLabel(self.formLayoutWidget)
        self.namaBahanBakuLabel.setObjectName(u"namaBahanBakuLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaBahanBakuLabel)

        self.EditNamaBahan = QLineEdit(self.formLayoutWidget)
        self.EditNamaBahan.setObjectName(u"EditNamaBahan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.EditNamaBahan)

        self.stokLabel = QLabel(self.formLayoutWidget)
        self.stokLabel.setObjectName(u"stokLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.stokLabel)

        self.EditStok = QLineEdit(self.formLayoutWidget)
        self.EditStok.setObjectName(u"EditStok")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditStok)

        self.iD_SupplierLabel = QLabel(self.formLayoutWidget)
        self.iD_SupplierLabel.setObjectName(u"iD_SupplierLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.iD_SupplierLabel)

        self.EditSupplier = QLineEdit(self.formLayoutWidget)
        self.EditSupplier.setObjectName(u"EditSupplier")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.EditSupplier)

        self.satuanLabel = QLabel(self.formLayoutWidget)
        self.satuanLabel.setObjectName(u"satuanLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.satuanLabel)

        self.EditSatuan = QLineEdit(self.formLayoutWidget)
        self.EditSatuan.setObjectName(u"EditSatuan")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.EditSatuan)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 170, 75, 24))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(140, 170, 75, 24))
        self.btnLihat = QPushButton(Form)
        self.btnLihat.setObjectName(u"btnLihat")
        self.btnLihat.setGeometry(QRect(350, 170, 75, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(240, 170, 75, 24))
        self.EditSearch = QLineEdit(Form)
        self.EditSearch.setObjectName(u"EditSearch")
        self.EditSearch.setGeometry(QRect(10, 230, 201, 20))
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(230, 230, 75, 24))
        self.btnKembali = QPushButton(Form)
        self.btnKembali.setObjectName(u"btnKembali")
        self.btnKembali.setGeometry(QRect(330, 230, 75, 24))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 5):
            self.tableWidget.setColumnCount(5)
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
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 290, 501, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iD_BahanBakuLabel.setText(QCoreApplication.translate("Form", u"ID_Bahan Baku", None))
        self.namaBahanBakuLabel.setText(QCoreApplication.translate("Form", u"Nama Bahan Baku", None))
        self.stokLabel.setText(QCoreApplication.translate("Form", u"Stok", None))
        self.iD_SupplierLabel.setText(QCoreApplication.translate("Form", u"ID_Supplier", None))
        self.satuanLabel.setText(QCoreApplication.translate("Form", u"Satuan", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnLihat.setText(QCoreApplication.translate("Form", u"LIHAT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.EditSearch.setPlaceholderText(QCoreApplication.translate("Form", u"Cari berdasarkan ID atau Nama Bahan Baku", None))
        self.btnCari.setText(QCoreApplication.translate("Form", u"CARI", None))
        self.btnKembali.setText(QCoreApplication.translate("Form", u"KEMBALI", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Bahan Baku", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Bahan Baku", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Stok", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Satuan", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"ID_Supplier", None));
    # retranslateUi

