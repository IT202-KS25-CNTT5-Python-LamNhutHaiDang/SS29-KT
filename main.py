from abc import ABC, abstractmethod


class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseCharacter):
            raise TypeError("Chỉ có thể cộng với một Character khác!")

        return self.base_hp + other.base_hp


class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5


class MagicalStance:
    def attack_enemy(self):
        return 150.0


class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        physical_damage = Warrior.attack_enemy(self)
        magical_damage = MagicalStance.attack_enemy(self)

        return physical_damage + magical_damage


class VolcanoZone:
    def activate_buff(self, character):
        character.strength *= 1.2

        print(
            "[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! "
            "Gia tăng +20% sức mạnh"
        )


def apply_battleground_effect(environment, character):
    environment.activate_buff(character)


def display_menu():
    print("\n=== RPG GAME CORE MENU ===")
    print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
    print("2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
    print("3. Thoát")


def create_spellblade():
    while True:
        try:
            hp = int(input("Nhập vào lượng máu cơ bản (HP): "))

            if hp <= 0:
                print("HP phải lớn hơn 0!")
                continue

            break

        except ValueError:
            print("HP phải là số nguyên!")

    while True:
        try:
            strength = int(input("Nhập chỉ số sức mạnh (Strength): "))

            if strength <= 0:
                print("Strength phải lớn hơn 0!")
                continue

            break

        except ValueError:
            print("Strength phải là số nguyên!")

    hero = Spellblade(hp, strength)

    print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")

    print("[MRO Architecture]: ", end="")
    print(
        " -> ".join(
            cls.__name__
            for cls in Spellblade.__mro__
            if cls.__name__ != "ABC"
        )
    )

    total_hp = hero + hero

    print(
        f"[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}"
    )

    return hero


def battle(hero):
    if hero is None:
        print("[Lỗi]: Vui lòng khởi tạo Spellblade trước!")
        return

    print("\n--- THI TRIỂN KHAI GIAO TRANH & DUCK TYPING ---")

    damage = hero.attack_enemy()

    print(
        f"[Đa hình] Spellblade vung kiếm ma thuật gây tổng sát thương: "
        f"{damage} DM"
    )

    volcano = VolcanoZone()

    print("[Duck Typing]: Xác thực môi trường trận đấu thành công!")

    apply_battleground_effect(volcano, hero)

    print(
        f"[Thông tin sau buff]: Strength hiện tại = "
        f"{hero.strength:.1f}"
    )

    print(
        f"[Sát thương mới]: "
        f"{hero.attack_enemy():.1f} DM"
    )


def main():
    current_hero = None

    while True:
        display_menu()

        choice = input("Chọn chức năng (1-3): ").strip()

        match choice:
            case "1":
                current_hero = create_spellblade()

            case "2":
                battle(current_hero)

            case "3":
                print("Thoát game!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")


if __name__ == "__main__":
    main()