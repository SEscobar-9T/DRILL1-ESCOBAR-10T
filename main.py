# working with numbers
from pyscript import display , document


def adding_numbers(e): # creating python functions
    addend1 = document.getElementById('num1').value # get values from functions
    addend2 = document.getElementById('num2').value
    divi1 = document.getElementById('num3').value

    sum = (addend1 + addend2) / 2 * divi1

display(f'The answer is {sum}', target = 'output')
