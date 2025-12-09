# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_main(object):
    def setupUi(self, main):
        if not main.objectName():
            main.setObjectName(u"main")
        main.resize(800, 600)
        self.actionData_Admin = QAction(main)
        self.actionData_Admin.setObjectName(u"actionData_Admin")
        self.actionData_Supplier = QAction(main)
        self.actionData_Supplier.setObjectName(u"actionData_Supplier")
        self.actionData_Bahan_Baku = QAction(main)
        self.actionData_Bahan_Baku.setObjectName(u"actionData_Bahan_Baku")
        self.actionData_Stok = QAction(main)
        self.actionData_Stok.setObjectName(u"actionData_Stok")
        self.actionData_Pengolahan_Produksi = QAction(main)
        self.actionData_Pengolahan_Produksi.setObjectName(u"actionData_Pengolahan_Produksi")
        self.actionData_Laporan = QAction(main)
        self.actionData_Laporan.setObjectName(u"actionData_Laporan")
        self.centralwidget = QWidget(main)
        self.centralwidget.setObjectName(u"centralwidget")
        main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuHalaman_Utama = QMenu(self.menubar)
        self.menuHalaman_Utama.setObjectName(u"menuHalaman_Utama")
        main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(main)
        self.statusbar.setObjectName(u"statusbar")
        main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman_Utama.menuAction())
        self.menuHalaman_Utama.addSeparator()
        self.menuHalaman_Utama.addAction(self.actionData_Admin)
        self.menuHalaman_Utama.addAction(self.actionData_Supplier)
        self.menuHalaman_Utama.addAction(self.actionData_Bahan_Baku)
        self.menuHalaman_Utama.addAction(self.actionData_Stok)
        self.menuHalaman_Utama.addAction(self.actionData_Pengolahan_Produksi)
        self.menuHalaman_Utama.addAction(self.actionData_Laporan)

        self.retranslateUi(main)

        QMetaObject.connectSlotsByName(main)
    # setupUi

    def retranslateUi(self, main):
        main.setWindowTitle(QCoreApplication.translate("main", u"main", None))
        self.actionData_Admin.setText(QCoreApplication.translate("main", u"Data Admin", None))
        self.actionData_Supplier.setText(QCoreApplication.translate("main", u"Data Supplier", None))
        self.actionData_Bahan_Baku.setText(QCoreApplication.translate("main", u"Data Bahan Baku", None))
        self.actionData_Stok.setText(QCoreApplication.translate("main", u"Data Stok", None))
        self.actionData_Pengolahan_Produksi.setText(QCoreApplication.translate("main", u"Data Pengolahan Produksi", None))
        self.actionData_Laporan.setText(QCoreApplication.translate("main", u"Data Laporan", None))
        self.menuHalaman_Utama.setTitle(QCoreApplication.translate("main", u"Halaman Utama", None))
    # retranslateUi

