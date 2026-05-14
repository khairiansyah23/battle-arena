class Character:
    def __init__(self, nama, hp, attack):
        self.nama = nama
        self.hp = hp
        self.attack = attack

    def tampil_info(self):
        print(f"Nama: {self.nama}")
        print(f"HP: {self.hp}")
        print(f"Attack: {self.attack}")

    def serang(self):
        print(f"{self.nama} menyerang dengan damage {self.attack}")


class Hero(Character):
    def __init__(self, nama, hp, attack, skill):
        super().__init__(nama, hp, attack)
        self.skill = skill

    def tampil_info(self):
        super().tampil_info()
        print(f"Skill Hero: {self.skill}")


class Monster(Character):
    def __init__(self, nama, hp, attack, jenis):
        super().__init__(nama, hp, attack)
        self.jenis = jenis

    def tampil_info(self):
        super().tampil_info()
        print(f"Jenis Monster: {self.jenis}")


# Subtyping
karakter_game = [
    Hero("hayabusa", 150, 40, "Shadow Slash"),
    Monster("Dragon", 200, 55, "Fire")
]

for karakter in karakter_game:
    print("==============")
    karakter.tampil_info()
    karakter.serang()