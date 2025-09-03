import random
import string
from termcolor import colored

try:
    len = int(input('Introduce la longitud de la pass: '))
    caracteres = string.ascii_letters + string.digits + string.punctuation


    password = ''.join(random.choice(caracteres) for _ in range(len))
    print (colored(f'La contraseña aleatoria es: {password}', 'red'))
except:
    print ('No se ha indicado la longitud.')

