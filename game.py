class Labirint():
    def __init__(self, size, seed):
        if size < 5:
            size += 5
        if size % 2 == 0:
            size += 1
        self.size = size
        self.start = (1, 1)
        self.seed = seed
        self.exit = (size - 2, size - 2)
        self.generate_labirint()
        self.place_rooms()
        
    def generate_seed(self):
        x = self.seed
        a = 1103515245
        c = 12345
        m = 2**31
        x = (a * x + c) % m
        self.seed = x
        return self.seed
        
    def generate_labirint(self):
        self.labirint = [['🌲' for _ in range(self.size)] for _ in range(self.size)]
        x, y = self.start
        self.labirint[y][x] = '  '
        stack = [(x, y)]
        while stack:
            x, y = stack[-1]
            sosedi = [[x+2, y], [x-2, y], [x, y+2], [x, y-2]]
            sosedi_good = []
            for nx, ny in sosedi:
                if (0 < nx < self.size and 0 < ny < self.size) and self.labirint[ny][nx] == '🌲':
                    sosedi_good.append([nx, ny])
            if sosedi_good:
                nx, ny = sosedi_good[(self.generate_seed() >> 16) % len(sosedi_good)]
                self.labirint[ny][nx] = '  '
                self.labirint[(y + ny) // 2][(x + nx) // 2] = '  '
                stack.append((nx, ny))
            else:
                stack.pop()
    def find_tupik(self):
        tupik = []
        for y in range(1, self.size - 1, 2):
            for x in range(1, self.size - 1, 2):
                if (x, y) == self.start or (x, y) == self.exit:
                    continue
                exits = 0
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    if self.labirint[y + dy][x + dx] != '🌲':
                        exits += 1
                if exits == 1:
                    tupik.append((x, y))
        return tupik   
    def place_rooms(self):
        self.rooms = {}
        for x, y in self.find_tupik():
            choice = (self.generate_seed() >> 16) % 3
            if choice == 0:
                self.rooms[(x, y)] = Room('Монстр', [Monster('Гоблин', 15, 4, 1)], [])
            elif choice == 1:
                self.rooms[(x, y)] = Room('Сокровище', [], [Item('Меч', 3, 0, 'weapon')])
            else:
                self.rooms[(x, y)] = Room('Пусто', [], [])
    def show(self, user):
        for y, row in enumerate(self.labirint):
            line = ''
            for x, cell in enumerate(row):
                if (x, y) == (user.pos_x, user.pos_y):
                    line += '🙂'
                elif (x, y) == self.exit:
                    line += '🚪'
                elif (x, y) in self.rooms:
                    room = self.rooms[(x, y)]
                    if not room.visited:
                        line += '❓'
                    elif room.monsters:
                        line += '👹'
                    elif room.items:
                        line += '🎁'
                    else:
                        line += cell
                else:
                    line += cell
            print(line)    
        
class User():
    def __init__(self, name, hp, attack, defense, pos_x, pos_y, inventory):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.inventory = inventory
        
    def walk(self, napravlenie, labirint):
        direction = {'w': (0, -1), 's': (0, 1), 'a': (-1, 0), 'd': (1, 0)}
        if napravlenie in direction:
            dx, dy = direction[napravlenie]
            new_x = self.pos_x + dx
            new_y = self.pos_y + dy
            if 0 <= new_x < len(labirint[0]) and 0 <= new_y < len(labirint):
                if labirint[new_y][new_x] != '🌲':
                    self.pos_x = new_x
                    self.pos_y = new_y
            

    def attack_monster(self, monster):
        damage = self.attack - monster.defense
        if damage > 0:
            monster.hp -= damage
        else:
            monster.hp -= 1
            
    def is_alive(self):
        return self.hp > 0
            
    
    
class Inventory():
    def __init__(self):
        self.items = []
        
    def add_item(self, item):
        self.items.append(item)
        
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            
    def enchant_item(self, item, enchantment):
        if item in self.items:
            item.enchant(enchantment)
            
            
            
class Item():
    def __init__(self, name, attack, defense, item_type):
        self.name = name
        self.attack = attack
        self.defense = defense
        self.item_type = item_type
        self.values = []
        
    def enchant(self, enchantment):
        self.values.append(enchantment)
        
        if enchantment == 'fire':
            self.attack += 5
        elif enchantment == 'sharpness':
            self.attack += 3
        elif enchantment == 'protection':
            self.defense += 2
            
    def change_user(self, user):
        if self.item_type == 'weapon':
            user.attack += self.attack
        elif self.item_type == 'armor':
            user.defense += self.defense
            
            
            
class Monster():
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense
        
    def attack_user(self, user):
        damage = self.attack - user.defense
        if damage > 0:
            user.hp -= damage
        else:
            user.hp -= 1
        
    def is_alive(self):
        return self.hp > 0
        
        
        
class Room():
    def __init__(self, room_type, monsters, items):
        self.room_type = room_type
        self.visited = False
        self.monsters = monsters
        self.items = items
        
    def add_monster(self, monster):
        self.monsters.append(monster)
        
    def remove_monster(self, monster):
        if monster in self.monsters:
            self.monsters.remove(monster)
            
    def add_item(self, item):
        self.items.append(item)
        
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)


def fight(user, monster):
    while user.is_alive() and monster.is_alive():
        user.attack_monster(monster)
        print(f"{user.name}: {user.hp} HP, {monster.name}: {monster.hp} HP")
        if monster.is_alive():
            monster.attack_user(user)
            print(f"{user.name}: {user.hp} HP, {monster.name}: {monster.hp} HP")
        else:
            monster.hp = 0
            print(f"{monster.name} побежден!")
            break
    if user.is_alive():
        return True
    else:
        print("Вы проиграли!")
        return False
    
    
    
"""hero = User("Gokasik", 30, 7, 2, 1, 1, Inventory())
goblin = Monster("Гоблин", 15, 4, 1)
print(fight(hero, goblin))"""
lab = Labirint(15, 20)
for row in lab.labirint: print(''.join(row))
    
    

    
    
