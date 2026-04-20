'''
LivingBeing → Animal → Dog

LivingBeing → attributes: species

Animal → attributes: diet

Dog → attributes: breed

Methods: breathe(), eat(), bark().
'''
class LivingBeing:
    def __init__(self,species):
        self.species =species
class Animal(LivingBeing):
    def __init__(self, species,diet):
        super().__init__(species)
        self.diet= diet
class Dog(Animal):
    def __init__(self, species, diet,breed):
        super().__init__(species, diet)
        self.breed= breed
D1 = Dog("German","Pedi","German Shephard")

