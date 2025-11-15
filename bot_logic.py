import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>123456789"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

def gen_emoje():
    emojes = ["😝","🫢","🫣","🤫","🤢","😥","😱","😥","😵","😶‍🌫️","🤨","🤢","👴","🙍‍♂️","🐔","🐣","🐽"]

    return random.choice(emojes)

def gen_money():
    count = random.randint(1,2)
    if count == 1:
        return "Орел"
    else:
        return "Решка"

