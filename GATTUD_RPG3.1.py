class Hero:
  def __init__(self, name, health, attack):
    self.name = name
    self.health = health
    self.attack = attack

  def take_damage(self, damage):
    self.health -= damage
    if self.health < 0:
      self.health = 0

  


arthur = Hero("Arthur", 100, 10)
morgana = Hero("Morgana", 100,15)

arthur.take_damage(arthur.attack)

# Simulate Arthur taking damage from Arthur's attack 1 time
for i in range(0):
  arthur.take_damage(arthur.attack)
  print(f"Arthur's health after attack: {arthur.health}")

print(f"Arthur's final health: {arthur.health}")
print(f"Morgana's health: {morgana.health}")
arthur
morgana
print(arthur)
arthur
vars(arthur)
