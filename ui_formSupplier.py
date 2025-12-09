# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formSupplier.ui'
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
        Form.resize(540, 546)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(20, 20, 331, 121))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iD_SupplierLabel = QLabel(self.formLayoutWidget)
        self.iD_SupplierLabel.setObjectName(u"iD_SupplierLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iD_SupplierLabel)

        self.EditSupplier = QLineEdit(self.formLayoutWidget)
        self.EditSupplier.setObjectName(u"EditSupplier")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditSupplier)

        self.namaSupplierLabel = QLabel(self.formLayoutWidget)
        self.namaSupplierLabel.setObjectName(u"namaSupplierLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaSupplierLabel)

        self.EditNama = QLineEdit(self.formLayoutWidget)
        self.EditNama.setObjectName(u"EditNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.EditNama)

        self.alamatLabel = QLabel(self.formLayoutWidget)
        self.alamatLabel.setObjectName(u"alamatLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.alamatLabel)

        self.EditAlamat = QLineEdit(self.formLayoutWidget)
        self.EditAlamat.setObjectName(u"EditAlamat")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditAlamat)

        self.teleponLabel = QLabel(self.formLayoutWidget)
        self.teleponLabel.setObjectName(u"teleponLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.teleponLabel)

        self.EditTelpon = QLineEdit(self.formLayoutWidget)
        self.EditTelpon.setObjectName(u"EditTelpon")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.EditTelpon)

        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(30, 190, 75, 24))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(130, 190, 75, 24))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(230, 190, 75, 24))
        self.EditSearch = QLineEdit(Form)
        self.EditSearch.setObjectName(u"EditSearch")
        self.EditSearch.setGeometry(QRect(20, 270, 201, 20))
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(240, 270, 75, 24))
        self.btnKembali = QPushButton(Form)
        self.btnKembali.setObjectName(u"btnKembali")
        self.btnKembali.setGeometry(QRect(330, 270, 75, 24))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(20, 320, 401, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iD_SupplierLabel.setText(QCoreApplication.translate("Form", u"ID_Supplier", None))
        self.namaSupplierLabel.setText(QCoreApplication.translate("Form", u"Nama Supplier", None))
        self.alamatLabel.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.teleponLabel.setText(QCoreApplication.translate("Form", u"Telepon", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.EditSearch.setPlaceholderText(QCoreApplication.translate("Form", u"Cari berdasarkan ID atau Nama Supplier", None))
        self.btnCari.setText(QCoreApplication.translate("Form", u"CARI", None))
        self.btnKembali.setText(QCoreApplication.translate("Form", u"KEMBALI", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Supplier", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Supplier", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Alamat", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Telepon", None));
    # retranslateUi

