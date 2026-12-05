#Exercises: Level 1
from string import ascii_letters, digits
import random
def random_user_id():
    char = ascii_letters + digits
    return ''.join(random.choices(char,k=6))
print(random_user_id())

def user_id_gen_by_user(char,total):
    character = ascii_letters + digits
    id = ''
    for i in range(total):
        uid = ''.join(random.choices(character,k=char))
        id += uid
        id += ' '
    return id
print(user_id_gen_by_user(10,4))

def rgb_color_gen():
    return (f'rgb({random.randint(0,255)},{random.randint(0,255)},{random.randint(0,255)})')
print(rgb_color_gen())

#Exercises: Level 2
