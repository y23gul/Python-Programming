from random import *
xmen = [f'Rogue', 'Gambit', 'Magneto', 'Storm', 'Phoenix', 'Mystique', 'Ice Man']
shuffle(xmen)
xmen.insert(6, "and")
print(', '.join(xmen) + ".")
