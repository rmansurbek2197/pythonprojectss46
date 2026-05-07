class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, name, quantity):
        if name in self.items:
            self.items[name] += quantity
        else:
            self.items[name] = quantity

    def remove_item(self, name, quantity):
        if name in self.items:
            if self.items[name] >= quantity:
                self.items[name] -= quantity
            else:
                print("Sizda yetarli miqdorda buyum mavjud emas.")
        else:
            print("Sizda bunday buyum mavjud emas.")

    def check_item(self, name):
        if name in self.items:
            return self.items[name]
        else:
            return 0

    def print_inventory(self):
        for name, quantity in self.items.items():
            print(f"{name}: {quantity}")


class Player:
    def __init__(self, name):
        self.name = name
        self.inventory = Inventory()
        self.health = 100
        self.strength = 10

    def pick_up(self, name, quantity):
        self.inventory.add_item(name, quantity)

    def drop(self, name, quantity):
        self.inventory.remove_item(name, quantity)

    def equip(self, name):
        if name in self.inventory.items:
            if name == "sword":
                self.strength += 5
            elif name == "shield":
                self.health += 20
            else:
                print("Sizda bunday buyum mavjud emas yoki u jihozlanmaydi.")
        else:
            print("Sizda bunday buyum mavjud emas.")


class Shop:
    def __init__(self):
        self.items = {"sword": 10, "shield": 20, "potion": 5}

    def sell_item(self, name, quantity):
        if name in self.items:
            if self.items[name] >= quantity:
                self.items[name] -= quantity
                return quantity
            else:
                print("Do'konimizda yetarli miqdorda buyum mavjud emas.")
        else:
            print("Do'konimizda bunday buyum mavjud emas.")


def main():
    player = Player("Player1")
    shop = Shop()
    while True:
        print("1. Buyum olish")
        print("2. Buyum tashlash")
        print("3. Buyumni jihozlash")
        print("4. Inventarni ko'rish")
        print("5. Do'konga kirish")
        print("6. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            name = input("Buyum nomi: ")
            quantity = int(input("Buyum miqdori: "))
            player.pick_up(name, quantity)
        elif choice == "2":
            name = input("Buyum nomi: ")
            quantity = int(input("Buyum miqdori: "))
            player.drop(name, quantity)
        elif choice == "3":
            name = input("Buyum nomi: ")
            player.equip(name)
        elif choice == "4":
            player.inventory.print_inventory()
        elif choice == "5":
            print("Do'kon inventari: ")
            for name, quantity in shop.items.items():
                print(f"{name}: {quantity}")
            name = input("Buyum nomi: ")
            quantity = int(input("Buyum miqdori: "))
            if shop.sell_item(name, quantity) is not None:
                player.pick_up(name, quantity)
        elif choice == "6":
            break


if __name__ == "__main__":
    main()