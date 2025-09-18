# Collecting and displaying data
from pyscript import display, document


def collecting_data(e):
    name = document.getElementById('''myname''').value # String
    age = document.getElementById('''myage''').value # String
    school = document.getElementById('''myschool''').value # String

    display(f'''{name} is a student who is {age} years old. This person studies at {school}. Nice one isn\'t?''', target="info")
