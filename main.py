
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivymd.uix.list import OneLineAvatarIconListItem
import sqlite3
import datetime
import csv

KV = """
ScreenManager:
    HomeScreen:
    AddBillScreen:
    BillScreen:

<HomeScreen>:
    name: "home"
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "自动记账APP"

        MDLabel:
            text: "欢迎使用截图识别自动记账软件"
            halign: "center"

        MDRaisedButton:
            text: "添加账单"
            pos_hint: {"center_x": 0.5}
            on_release: app.root.current = "add"

        MDRaisedButton:
            text: "查看账单"
            pos_hint: {"center_x": 0.5}
            on_release: app.load_bills()

<AddBillScreen>:
    name: "add"
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "添加账单"
            left_action_items: [["arrow-left", lambda x: app.go_home()]]

        MDTextField:
            id: amount
            hint_text: "金额"

        MDTextField:
            id: category
            hint_text: "分类"

        MDTextField:
            id: shop
            hint_text: "商户"

        MDTextField:
            id: remark
            hint_text: "备注"

        MDRaisedButton:
            text: "保存"
            pos_hint: {"center_x": 0.5}
            on_release: app.add_bill(
                amount.text,
                category.text,
                shop.text,
                remark.text
            )

<BillScreen>:
    name: "bill"
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: "账单列表"
            left_action_items: [["arrow-left", lambda x: app.go_home()]]

        ScrollView:
            MDList:
                id: bill_list
"""

class HomeScreen(Screen):
    pass

class AddBillScreen(Screen):
    pass

class BillScreen(Screen):
    pass

class BillApp(MDApp):
    def build(self):
        self.init_db()
        return Builder.load_string(KV)

    def init_db(self):
        self.conn = sqlite3.connect("bill.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS bill (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            create_time TEXT,
            amount REAL,
            category TEXT,
            shop TEXT,
            remark TEXT
        )
        """)
        self.conn.commit()

    def add_bill(self, amount, category, shop, remark):
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        self.cursor.execute(
            "INSERT INTO bill (create_time, amount, category, shop, remark) VALUES (?, ?, ?, ?, ?)",
            (now, float(amount), category, shop, remark)
        )
        self.conn.commit()
        self.root.current = "home"

    def load_bills(self):
        self.root.current = "bill"
        bill_list = self.root.get_screen("bill").ids.bill_list
        bill_list.clear_widgets()

        self.cursor.execute("SELECT * FROM bill ORDER BY id DESC")
        rows = self.cursor.fetchall()

        for row in rows:
            text = f"{row[1]} | ¥{row[2]} | {row[3]}"
            item = OneLineAvatarIconListItem(text=text)
            bill_list.add_widget(item)

    def go_home(self):
        self.root.current = "home"

BillApp().run()
