class Character:
    def __init__(self, name, health, power):
        self.name = name
        self.health = health
        self.power = power

    def attack(self, enemy):
        enemy.health -= self.power
        return f"{self.name} {enemy.name} ga {self.power} zarar yetkazdi"

    def is_alive(self):
        return self.health > 0

    def status(self):
        return f"{self.name} | Health: {self.health}"


hero = Character("Hero", 100, 20)
enemy = Character("Enemy", 80, 15)

print(hero.attack(enemy))
print(enemy.status())

print(enemy.attack(hero))
print(hero.status())
