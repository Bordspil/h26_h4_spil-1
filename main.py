#====================#
#==== Verkefni 5 ====#
#====================#

import neopixel
from machine import Pin, PWM
from time import sleep_ms
import random


#====================#
#==== Stillingar ====#

hatalari = PWM(Pin(15), 200000)
pin = Pin(8, Pin.OUT)
num= random.randint(0,15)
np = neopixel.NeoPixel(pin, 16)
takki_A = Pin(10, Pin.IN, Pin.PULL_UP)
takki_B = Pin(11, Pin.IN, Pin.PULL_UP)
red   =  [ 255, 0, 0]
blue= [0,0,255]
off   =  [ 0, 0, 0]
led = neopixel.NeoPixel(Pin(9, Pin.OUT), 55)
player1=0
player2=1
turn=0
player_value_1=0
player_value_2=0
counter_neg=4
counter_pos=1
bombs_neg_list=[]
bombs_pos_list=[]

#==== Staðsetning reita á led borða ====#

R1 = [led[0], led[1], led[2]]  #Staðsetning reit 1 á led borða
R2 = led[7]  #Staðsetning reit 2 á led borða
R3 = led[9]  #Staðsetning reit 3 á led borða
R4 = led[11]  #Staðsetning reit 4 á led borða
R5 = led[12]  #Staðsetning reit 5 á led borða
R6 = led[14]  #Staðsetning reit 6 á led borða
R7 = led[16]  #Staðsetning reit 7 á led borða
R8 = led[18]  #Staðsetning reit 8 á led borða
R9 = led[19]  #Staðsetning reit 9 á led borða
R10 = led[21] #Staðsetning reit 10 á led borða
R11 = led[22] #Staðsetning reit 11 á led borða
R12 = led[24] #Staðsetning reit 12 á led borða
R13 = led[26] #Staðsetning reit 13 á led borða
R14 = led[28] #Staðsetning reit 14 á led borða
R15 = led[30] #Staðsetning reit 15 á led borða
R16 = led[31] #Staðsetning reit 16 á led borða
R17 = led[33] #Staðsetning reit 17 á led borða
R18 = led[35] #Staðsetning reit 18 á led borða
R19 = led[37] #Staðsetning reit 19 á led borða
R20 = led[39] #Staðsetning reit 20 á led borða
R21 = led[41] #Staðsetning reit 21 á led borða
R22 = led[43] #Staðsetning reit 22 á led borða
R23 = led[45] #Staðsetning reit 23 á led borða
R24 = led[47] #Staðsetning reit 24 á led borða
R25 = [led[52], led[53], led[54]] #Staðsetning reit 25 á led borða

#=====================================================================#
#==== Reitir fyrir spilara (P) ====#

R_P1 = [R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25] #Reitir fyrir P1
R_P2 = [R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25] #Reitir fyrir P2

#================================================================================================================================================#
#====  ====#

while True:
    if takki_A.value() ==0:
        counter=8
        spin=0
        while counter!=0:
            np[spin] = red#neo
            np.write()#neo
            sleep_ms(100)#neo
            np[spin]=off#neo
            spin+=1#neo
            if spin==16:#neo
                spin-=16#neo
                counter-=1#neo
        if num%2==0:#neo
            num-=1#neo
        np[num]=red#neo
        np.write()#neo
        hatalari.duty(512) # Kveikir á hátalara
        hatalari.freq(4444)
        sleep_ms(250)      # í 250 ms.
        hatalari.duty(0)
        space=num*-1


    if takki_B.value() ==0:
        counter=8#neo
        spin=0#neo
        while counter!=0:#neo
            np[spin] = blue#neo
            np.write()#neo
            sleep_ms(100)#neo
            np[spin]=off#neo
            spin+=1#neo
            if spin==16:#neo
                spin-=16#neo
                counter-=1#neo
        if num%2==0:
            num-=1
            if num==-1:
                num=15
        np[num]=blue#neo
        np.write()#neo
        hatalari.duty(512) # Kveikir á hátalara
        hatalari.freq(4444)
        sleep_ms(250)      # í 250 ms.
        hatalari.duty(0)
        space=num


#===================================================#
#====  ====#

#code to shut off roulette
neg=False
pos=False

while False: #insert name for the button
    if pos==True:
        np[spin] = blue#neo
        np.write()#neo
        sleep_ms(100)#neo
        np[spin]=off#neo
    elif neg==True:
        np[spin] = red
        np.write()
        sleep_ms(100)
        np[spin]=off
    else:
        print('error in stop_code.py')

#=========================================#
#====  ====#

while counter_neg !=0:
    bombs_neg=random.randint(1,5)
    bombs_neg_list.append(bombs_neg)
    counter_neg-=1
    if turn==player1:
        player_value_1+=space
        if space in bombs_neg_list:
            player_value_1+=7
        turn+=1
    elif turn==player2:
        player_value_2+=space
        if space in bombs_neg_list:
            player_value_2+=7
        turn-=1


while counter_pos !=0:
    bombs_pos=random.randint(0,5)
    bombs_pos_list.append(bombs_pos)
    counter_pos-=1
    if turn==player1:
        player_value_1+=space
        if space in bombs_pos_list:
            player_value_1+=7
        turn+=1
    elif turn==player2:
        player_value_2+=space
        if space in bombs_pos_list:
            player_value_2+=7
        turn-=1
