import sqlite3
import requests
from datetime import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QLineEdit, QHBoxLayout, QComboBox, \
    QLCDNumber



def convert_currency():
    try:
        amount = float(textinput.text())
        from_currency = combo.currentText()
        to_currency = combo1.currentText()


        rates = {
            "рубль": 1,
            "доллор": usd_rate,
            "евро": eur_rate,
            "теньге": 0.18
        }

        # Конвертация
        result = amount * rates[from_currency] / rates[to_currency]
        ss.display(f"{result:.2f}")
    except ValueError:
        ss.display("Error")
    except ZeroDivisionError:
        ss.display("Error")


app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Конвертер валют')
main_win.resize(600, 500)


current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
url = "https://cbr-xml-daily.ru/daily_json.js"

response = requests.get(url)
data = response.json()
usd_rate = data['Valute']['USD']['Value']
eur_rate = data['Valute']['EUR']['Value']


conn = sqlite3.connect('currency.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS rates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date_time TEXT,
        usd_rate REAL,
        eur_rate REAL
    )
''')
cursor.execute('''
    INSERT INTO rates (date_time, usd_rate, eur_rate)
    VALUES (?, ?, ?)
''', (current_time, usd_rate, eur_rate))
conn.commit()


list1 = QLabel("Перевести из:")
textinput = QLineEdit()
combo = QComboBox()
combo.addItems(["теньге", "доллор", "евро", "рубль"])

list2 = QLabel("Перевести в:")
combo1 = QComboBox()
combo1.addItems(["теньге", "доллор", "евро", "рубль"])

perevod = QPushButton("Перевести")
perevod.clicked.connect(convert_currency)

ss = QLCDNumber()
ss.setDigitCount(10)

del_all2 = QPushButton("Удалить все")
del_all2.clicked.connect(lambda: textinput.clear())


main_horizon = QHBoxLayout()
vertical1 = QVBoxLayout()
vertical3 = QVBoxLayout()


vertical1.addWidget(list1, alignment=Qt.AlignmentFlag.AlignCenter)
vertical1.addWidget(textinput, alignment=Qt.AlignmentFlag.AlignCenter)
vertical1.addWidget(combo, alignment=Qt.AlignmentFlag.AlignCenter)


vertical3.addWidget(list2, alignment=Qt.AlignmentFlag.AlignCenter)
vertical3.addWidget(combo1, alignment=Qt.AlignmentFlag.AlignCenter)
vertical3.addWidget(perevod, alignment=Qt.AlignmentFlag.AlignCenter)
vertical3.addWidget(ss, alignment=Qt.AlignmentFlag.AlignCenter)
vertical3.addWidget(del_all2, alignment=Qt.AlignmentFlag.AlignCenter)


main_horizon.addLayout(vertical1)
main_horizon.addLayout(vertical3)

main_win.setLayout(main_horizon)

conn.close()
main_win.show()
app.exec()