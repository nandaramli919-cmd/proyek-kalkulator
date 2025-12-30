
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.gridlayout import GridLayout
import random


class myapp(App):

    benar = 0
    salah = 0

    # memilih operasi acak pertama
    operasi = random.choice(["+", "-", "*", ":"])

    angka1 = random.randint(1, 100)
    angka2 = random.randint(1, 100)

    # Jika operasi pengurangan, pastikan* angka1 > angka2
    if operasi == "-" and angka2 > angka1:
        angka1, angka2 = angka2, angka1
    # Jika operasi pembagian, pastikan angka2 != 0 dan angka1 habis dibagi angka2
    elif operasi == ":":
        angka2 = random.randint(1, 10)  # Batasi pembagi agar tidak terlalu besar
        angka1 = angka2 * random.randint(1, 10)  # Pastikan habis dibagi

    # hitung total
    if operasi == "+":
        total = angka1 + angka2
    elif operasi == "-":
        total = angka1 - angka2
    elif operasi == "*":
        total = angka1 * angka2
    elif operasi == ":":
        total = angka1 // angka2  # Integer division

    def build(self):

        layout_utama = GridLayout(
            cols=1,
            row_force_default=True,
            row_default_height=80,
            spacing=50,
            padding=40
        )

        # Judul aplikasi
        label1 = Label(
            text="Aplikasi Tambah, Kurang, Kali & Bagi",
            font_size=35
        )

        # Label soal
        self.label2 = Label(
            text=f"{self.angka1} {self.operasi} {self.angka2} =",
            font_size=60
        )

        layout_utama.add_widget(label1)
        layout_utama.add_widget(self.label2)

        # Layout input dan tombol
        layout_isi = GridLayout(
            cols=2,
            row_force_default=True,
            padding=40,
            spacing=20,
            row_default_height=80
        )

        self.entry = TextInput(
            hint_text="Jawaban",
            font_size=40
        )

        button = Button(
            text="Cek",
            font_size=40,
            size_hint=(0.3, 1),
            on_press=self.periksa
        )

        layout_utama.add_widget(layout_isi)
        layout_isi.add_widget(self.entry)
        layout_isi.add_widget(button)

        # Layout nilai benar & salah
        layout_nilai = GridLayout(
            cols=1,
            row_force_default=True,
            row_default_height=200
        )

        self.label3 = Label(
            text=f"Benar = {self.benar}\nSalah = {self.salah}",
            font_size=40
        )

        layout_utama.add_widget(layout_nilai)
        layout_nilai.add_widget(self.label3)

        return layout_utama

    # Fungsi pengecekan
    def periksa(self, obj):

        data = self.entry.text

        if data.isdigit():

            # Cek jawaban
            if int(data) == self.total:
                self.benar += 1
            else:
                self.salah += 1

            self.entry.text = ""

            # Buat soal baru
            self.operasi = random.choice(["+", "-", "*", ":"])
            self.angka1 = random.randint(1, 100)
            self.angka2 = random.randint(1, 100)

            # Untuk pengurangan, hindari hasil minus
            if self.operasi == "-" and self.angka2 > self.angka1:
                self.angka1, self.angka2 = self.angka2, self.angka1
            # Untuk pembagian, pastikan angka2 != 0 dan angka1 habis dibagi angka2
            elif self.operasi == ":":
                self.angka2 = random.randint(1, 10)  # Batasi pembagi agar tidak terlalu besar
                self.angka1 = self.angka2 * random.randint(1, 10)  # Pastikan habis dibagi

            # Hitung total
            if self.operasi == "+":
                self.total = self.angka1 + self.angka2
            elif self.operasi == "-":
                self.total = self.angka1 - self.angka2
            elif self.operasi == "*":
                self.total = self.angka1 * self.angka2
            elif self.operasi == ":":
                self.total = self.angka1 // self.angka2  # Integer division

            # Update soal
            self.label2.text = f"{self.angka1} {self.operasi} {self.angka2} ="

            # Update skor
            self.label3.text = f"Benar = {self.benar}\nSalah = {self.salah}"

        else:
            self.entry.text = ""


myapp().run()