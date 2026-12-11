#==========================================#
#==== Spil / Lokaverkefni / Verksmiðja ====#
#==========================================#
#====== Jóhann Einar og Róbert Orri ======#
#=========================================#

import neopixel
from machine import Pin, PWM
from time import sleep_ms
import random


#====================#
#==== Stillingar ====#

hátalari = PWM(Pin(15), freq=4444, duty=0)         # hátalarinn = pin 15
np = neopixel.NeoPixel(Pin(8, Pin.OUT), 16)        # rúllettan = pin 8 - 16 ljós
led = neopixel.NeoPixel(Pin(9, Pin.OUT), 57)       # borðinn = pin 9 - 55 ljós
takki_A = Pin(10, Pin.IN, Pin.PULL_UP)             # rauði takkinn = pin 10
takki_B = Pin(11, Pin.IN, Pin.PULL_UP)             # græni takkinn = pin 11
takki_C = Pin(12, Pin.IN, Pin.PULL_UP)             # blái takkin = pin 12


red = [255, 0, 0]             # rauður
green = [0, 255, 0]           # grænn
yellow = [255, 255, 0]        # gulur
blue = [0, 0, 255]            # blár
purple = [255, 0, 255]        # fjólublár
off = [0, 0, 0]               # ekkert ljós

hraði = 30                # hvað ljósið á rúllettunni er lengi á hverju ljósi
athugun = 3               # hvað það líða margar ms á milli þess sem takkarnir eru skoðaðir
skref_hraði = 250         # hvað kallinn er lengi á hverjum reit þegar hann labbar
blikk_hraði = 400         # hvað kallinn blikkar hratt meðan rúllettan snýst
rúlletta_staða = 0        # Staðsetning ljósins

player1 = 0                    # P1 = 0
player2 = 1                    # P2 = 1
turn = 0                       # hver á að gera   -   0 er P1 og 1 er P2
stöður = [0, 0]                # staðsetning P1 og P2    -   0 er fyrsti reitur og 24 er síðasti
litir = [purple, green]        # P1 =fjólublár og P2 = grænn
ljós_á_enda = [0, 2]           # á fyrsta og síðasta reit er P1 á fyrsta ljósinu og P2 á þriðja

bombs_neg_list = []        # rauðu gildrurna
bombs_pos_list = []        # gulu gildrurnar


#==== Staðsetning reita á led borða ====#

R1 = [0, 1, 2]       # reitur 1 er hér á borðanum - byrjunin
R2 = [7]             # reitur 2 er hér á borðanum
R3 = [9]             # reitur 3 er hér á borðanum
R4 = [11]            # reitur 4 er hér á borðanum
R5 = [12]            # reitur 5 er hér á borðanum
R6 = [14]            # reitur 6 er hér á borðanum
R7 = [16]            # reitur 7 er hér á borðanum
R8 = [18]            # reitur 8 er hér á borðanum
R9 = [20]            # reitur 9 er hér á borðanum
R10 = [22]           # reitur 10 er hér á borðanum
R11 = [23]           # reitur 11 er hér á borðanum
R12 = [26]           # reitur 12 er hér á borðanum
R13 = [28]           # reitur 13 er hér á borðanum
R14 = [30]           # reitur 14 er hér á borðanum
R15 = [32]           # reitur 15 er hér á borðanum
R16 = [33]           # reitur 16 er hér á borðanum
R17 = [35]           # reitur 17 er hér á borðanum
R18 = [37]           # reitur 18 er hér á borðanum
R19 = [39]           # reitur 19 er hér á borðanum
R20 = [41]           # reitur 20 er hér á borðanum
R21 = [43]           # reitur 21 er hér á borðanum
R22 = [45]           # reitur 22 er hér á borðanum
R23 = [47]           # reitur 23 er hér á borðanum
R24 = [49]           # reitur 24 er hér á borðanum
R25 = [54, 55, 56]   # reitur 25 er hér á borðanum - endirinn

reitir = [R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25]  # allir reitirnir í röð
#         0   1   2   3   4   5   6   7   8   9    10   11   12   13   14   15   16   17   18   19   20   21   22   23   24


#======================================================================================================================================================#
#==== Leikurinn ====#

print('P1 á leik')      # P1 byrjar

while True:        # leikurinn byrjar og hættir ekki fyrr en einhver vinnur

    if turn == player1:       # ef P1 á að gera
        annar = player2       # er hinn kallinn P2
        
    else:                     # ef P2 á að gera
        annar = player1       # er hinn kallinn P1


    #==== búa til nýjar gildrur ====#
        
    # 4 gildrur í 5 reitum fyrir aftan kallinn og 1 gildra í 5 reitum fyrir framan hann
    # það koma aldrei gildrur á síðasta reitinn

    staða = stöður[turn]       # hvar kallinn sem á að gera er
    bombs_neg_list = []        # henda gömlu rauðu gildrunum
    bombs_pos_list = []        # henda gömlu gulu gildrunum
    fyrir_aftan = []           # hér koma reitirnir fyrir aftan kallin
    fyrir_framan = []          # hér koma reitirnir fyrir framan kallin
    
    for i in range(1, 6):                          # skoða 5 reiti í burtu
        if staða - i >= 0:                         # ef reiturinn fyrir aftan er á borðinu
            fyrir_aftan.append(staða - i)          # þá má setja gildru þar
            
        if staða + i <= 23:                        #  ef reiturinn fyrir framan er ekki endirinn
            fyrir_framan.append(staða + i)         # þá má setja gildru þar


    gildrur = []      # hér koma reitirnir sem fá gildru
    fjöldi = 4        # 4 gildrur fyrir aftan
    
    if len(fyrir_aftan) < 4:             # það eru ekki 4 reitir fyrir aftan
        fjöldi = len(fyrir_aftan)        # þá koma eins margar og hægt er
        
    while len(gildrur) != fjöldi:                                      # gera þetta þangað til það eru komnar nógu margar gildrur
        x = fyrir_aftan[random.randint(0, len(fyrir_aftan) - 1)]       # velja einhvern reit fyrir aftan
        
        if x not in gildrur:            # ef það er ekki gildra þar
            gildrur.append(x)           # setja gildru þar
            
    if len(fyrir_framan) > 0:                                          # ef það er einhver reitur fyrir framan
        x = fyrir_framan[random.randint(0, len(fyrir_framan) - 1)]     # velja einhvern reit fyrir framan
        gildrur.append(x)                                              # setja gildru þar


    for reitur in gildrur:     # fara í gegnum allar gildrurnar
        
        if random.randint(0, 1) == 0:         # Random hvort gildran sé gul eða rauð
            bombs_neg_list.append(reitur)     # ef það kemur 0 þá er hún rauð
            
        else:                                # en ef það kemur eithvað annað
            bombs_pos_list.append(reitur)    # er hún gul


    #==== Uppfærir borðið ====#
            
    sýnilegur = True      # kallinn sem á að gera séstst
    led.fill(off)         # slekkur á öllu borðinu 
    
    for reitur in bombs_neg_list:   # skoðar rauðu gildrurnar
        for i in reitir[reitur]:    # og ljósin á reitnum
            led[i] = red            #gera ljósin rauð
            
    for reitur in bombs_pos_list:     # skoðagulu gildrurnar
        for i in reitir[reitur]:      # og ljósin á reitnum
            led[i] = yellow           # gera ljósin gul
            
    for p in [annar, turn]:                                             # fyrst eithver kall og svo sá sem á að gera
        if p != turn or sýnilegur == True:                              # ekki teikna hann sem á að gera ef hann á að vera falinn
            if stöður[p] == 0 or stöður[p] == 24:                       # fyrsti og síðasti reiturinn eru með 3 ljós
                led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]       # hver karl fær sitt ljós á fyrsta og síðasta reit
                
            else:                                   # allir hinir reitirnir
                for i in reitir[stöður[p]]:         # fara í gegnum ljósin á reitnum
                    led[i] = litir[p]               # lita ljósin í litnum hans
                    
    led.write()      # senda litina á borðið


    #==== hryngurinn snýst ====#
    
    # ljósið fer hring eftir hring þangað til maður ýtir á bláa takkann
    # maður má ýta á rauða og græna takkann eins oft og maður vill

    while takki_C.value() == 0:   # ef maður er ennþá að halda bláa takkanum niðri síðan síðast
        sleep_ms(10)              # þá bíða þangað til maður sleppir
    litur = green                 # ljósið byrjar grænt
    spin = rúlletta_staða         # ljósið byrjar þar sem það stoppaði síðast
    blikk_tími = 0                # teljari fyrir blikkið
    sýnilegur = True              # kallinn sést fyrst
    stoppað = False               # þetta verður True þegar maður ýtir á bláa takkann

    while stoppað == False:     # snúast þangað til maður ýtir á bláa takkann
        np.fill(off)            # slökkva á allri rúllettunni
        np[spin] = litur        # kveikja á ljósinu sem er komið að
        np.write()              # senda það á rúllettuna

        for t in range(hraði // athugun):    # ljósið bíður í 30 ms og athugar takkana á 3 ms fresti
            
            if takki_A.value() == 0 and litur != red:      # ef maður ýtir á rauða og ljósið er ekki rautt
                litur = red                                # þá verður það rautt
                np[spin] = litur                           # setja rauða litinn á ljósið
                np.write()                                 # senda það á rúllettuna
                
            elif takki_B.value() == 0 and litur != green:  # ef maður ýtir á græna og ljósið er ekki grænt
                litur = green                              # þá verður það grænt
                np[spin] = litur                           # setja græna litinn á ljósið
                np.write()                                 # senda það á rúllettuna

            if takki_C.value() == 0:               # ef maður ýtir á bláa takkann
                while takki_C.value() == 0:        # þá bíða þangað til maður sleppir
                    sleep_ms(10)                   # bíða smá
                sleep_ms(50)                       # bíða smá meira svo takkinn ruglist ekki
                rúlletta_staða = spin              # muna hvar ljósið stoppaði
                stoppað = True                     # nú er rúllettan stoppuð
                break                              # hætta í for lykkjunni

            sleep_ms(athugun)                      # bíða í 3 ms
            blikk_tími = blikk_tími + athugun      # bæta 3 við blikk teljarann
            
            if blikk_tími >= blikk_hraði:          # ef það er kominn tími til að blikka
                blikk_tími = 0                     # byrja að telja aftur
                
                if sýnilegur == True:      # ef kallinn sést
                    sýnilegur = False      # þá fela hann
                    
                else:                      # ef hann sést ekki
                    sýnilegur = True       # þá sýna hann aftur


                #==== Uppfærir borðið ====#
                    
                led.fill(off)                      # slekkur á öllu borðinu
                
                for reitur in bombs_neg_list:      # skoðar rauðu gildrurnar
                    for i in reitir[reitur]:       # og ljósin á reitnum
                        led[i] = red               # gera ljósin rauð
                        
                for reitur in bombs_pos_list:      # skoðar gulu gildrurnar
                    for i in reitir[reitur]:       # og ljósin á reitnum
                        led[i] = yellow            # gera ljósin gul
                        
                for p in [annar, turn]:                                            # fyrst einhver kall og svo sá sem á að gera
                    if p != turn or sýnilegur == True:                             # ekki teikna hann sem á að gera ef hann á að vera falinn
                        if stöður[p] == 0 or stöður[p] == 24:                      # fyrsti og síðasti reiturinn eru með 3 ljós
                            led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]      # hver karl fær sitt ljós á fyrsta og síðasta reit
                            
                        else:                                 # allir hinir reitirnir
                            for i in reitir[stöður[p]]:       # fara í gegnum ljósin á reitnum
                                led[i] = litir[p]             # lita ljósin í litnum hans
                                
                led.write()      # senda litina á borðið
                

        if stoppað == False:        # ef rúllettan er ekki stoppuð
            spin = spin + 1         # þá fer ljósið eitt áfram
            if spin == 16:          # ef það er komið hringinn
                spin = spin - 16    # þá byrjar það aftur á 0


    #==== Uppfærir borðið ====#

    # svo kallinn hætti að blikka
                
    sýnilegur = True    # kallinn sem á að gera sést
    led.fill(off)       # slekkur á öllu borðinu
    
    for reitur in bombs_neg_list:     # skoðar rauðu gildrurnar
        for i in reitir[reitur]:      # og ljósin á reitnum
            led[i] = red              # gera ljósin rauð
            
    for reitur in bombs_pos_list:      # skoðar gulu gildrurnar
        for i in reitir[reitur]:       # og ljósin á reitnum
            led[i] = yellow            # gera ljósin gul
            
    for p in [annar, turn]:                                         # fyrst einhver kall og svo sá sem á að gera
        if p != turn or sýnilegur == True:                          # ekki teikna hann sem á að gera ef hann á að vera falinn
            if stöður[p] == 0 or stöður[p] == 24:                   # fyrsti og síðasti reiturinn eru með 3 ljós
                led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]   # hver karl fær sitt ljós á fyrsta og síðasta reit
                
            else:                                  # allir hinir reitirnir
                for i in reitir[stöður[p]]:        # fara í gegnum ljósin á reitnum
                    led[i] = litir[p]              # lita ljósin í litnum hans
    led.write()                                    # senda litina á borðið


    #==== bíb ====#
    hátalari.freq(4444)        # velja hljóðið
    hátalari.duty(512)         # kveikja á hátalaranum
    sleep_ms(250)              # láta hann pípa í 250 ms
    hátalari.duty(0)           # slökkva á honum


    #==== hvað fer maður marga reiti ====#

    # hryngurinn er skiptur í 5 hluta sem byrja á ljósi 0, 3, 6, 10 og 13
    # ef ljósið er rautt fer maður aftur á bak

    if spin == 7 or spin == 8 or spin == 9:                           # ljós 7, 8 og 9
        space = 1                                                     # þá fer maður 1
    elif spin == 10 or spin == 11 or spin == 12:                      # ljós 10, 11 og 12
        space = 2                                                     # þá fer maður 2
    elif spin == 0 or spin == 15 or spin == 14 or spin == 13:         # ljós 0, 15, 14 og 13
        space = 3                                                     # þá fer maður 3
    elif spin == 1 or spin == 2 or spin == 3:                         # ljós 1, 2 og 3
        space = 4                                                     # þá fer maður 4
    else:                                                             # ljós 0, 1 og 2
        space = 5                                                     # þá fe r maður 5
    if litur == red:                                                  # ef ljósið var rautt
        space = -space                                                # þá fer maður aftur á bak


    #==== kallinn færir sig ====#

    # ef hann fer lengra aftur en byrjunin þá skoppar hann aftur áfram
    # ef hann fer lengra en endirinn þá stoppar hann á endanum
    # ef hann lendir á gulri gildru fer hann 7 reiti áfram

    mark = stöður[turn] + space   # hingað á kallinn að fara

    if mark < 0:                  # ef hann fer lengra aftur en byrjunin
        leikmaður = turn          # það er kallinn sem á að gera sem labbar
        til = 0                   # hann labbar fyrst á byrjunarreitinn
        
        while stöður[leikmaður] != til:                     # labba þangað til hann er kominn
            if til > stöður[leikmaður]:                     # ef hann á að fara áfram
                stöður[leikmaður] = stöður[leikmaður] + 1   # þá fer hann einn áfram
                
            else:                                           # ef hann á að fara aftur á bak
                stöður[leikmaður] = stöður[leikmaður] - 1   # þá fer hann einn aftur á bak

            #==== Uppfærir borðið ====#
            sýnilegur = True                       # kallinn sem á að gera sést
            led.fill(off)                          # slekkur á öllu borðinu
            
            for reitur in bombs_neg_list:          # skoðar rauðu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = red                   # gera ljósin rauð
                    
            for reitur in bombs_pos_list:          # skoðar gulu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = yellow                # gera ljósin gul
                    
            for p in [annar, turn]:                                         # fyrst einhver kall og svo sá sem á að gera
                if p != turn or sýnilegur == True:                          # ekki teikna hann sem á að gera ef hann á að vera falinn
                    if stöður[p] == 0 or stöður[p] == 24:                   # fyrsti og síðasti reiturinn eru með 3 ljós
                        led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]   # hver karl fær sitt ljós á fyrsta og síðasta reit
                        
                    else:                              # allir hinir reitirnir
                        for i in reitir[stöður[p]]:    # fara í gegnum ljósin á reitnum
                            led[i] = litir[p]          # lita ljósin í litnum hans
                            
            led.write()              # senda litina á borðið
            sleep_ms(skref_hraði)    # bíða smá svo maður sjái hann labba
            
            
        mark = -mark                 # svo skoppar hann aftur áfram

    if mark > 24:    # ef hann fer lengra en endirinn
        mark = 24    # þá stoppar hann á endanum


    leikmaður = turn                               # það er kallinn sem á að gera sem labbar
    til = mark                                     # hann labbar á reitinn sem hann fékk
    
    while stöður[leikmaður] != til:                     # labba þangað til hann er kominn
        
        if til > stöður[leikmaður]:                     # ef hann á að fara áfram
            stöður[leikmaður] = stöður[leikmaður] + 1   # þá fer hann einn áfram
            
        else:                                           # ef hann á að fara aftur á bak
            stöður[leikmaður] = stöður[leikmaður] - 1   # þá fer hann einn aftur á bak

        #==== Uppfærir borðið ====#
            
        sýnilegur = True       # kallinn sem á að gera sést
        led.fill(off)          # slekkur á öllu borðinu
        
        for reitur in bombs_neg_list:     # skoðar rauðu gildrurnar
            for i in reitir[reitur]:      # og ljósin á reitnum
                led[i] = red              # gera ljósin rauð
                
        for reitur in bombs_pos_list:    # skoðar gulu gildrurnar
            for i in reitir[reitur]:     # og ljósin á reitnum
                led[i] = yellow          # gera ljósin gul
                
        for p in [annar, turn]:                                         # fyrst einhver kall og svo sá sem á að gera
            if p != turn or sýnilegur == True:                          # ekki teikna hann sem á að gera ef hann á að vera falinn
                if stöður[p] == 0 or stöður[p] == 24:                   # fyrsti og síðasti reiturinn eru með 3 ljós
                    led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]   # hver karl fær sitt ljós á fyrsta og síðasta reit
                    
                else:                              # allir hinir reitirnir
                    for i in reitir[stöður[p]]:    # fara í gegnum ljósin á reitnum
                        led[i] = litir[p]          # lita ljósin í litnum hans
                        
        led.write()              # senda litina á borðið
        sleep_ms(skref_hraði)    # bíða smá svo maður sjái hann labba


    if mark in bombs_pos_list:                 # ef hann lenti á gulri gildru
        print('Gul gildra! 7 reitir áfram')    # segja að hann hafi lent á gulri gildru
        hátalari.freq(4444)                    # velja hljóðið
        hátalari.duty(512)                     # kveikja á hátalaranum
        sleep_ms(250)                          # láta hann pípa í 250 ms
        hátalari.duty(0)                       # slökkva á honum
        mark = mark + 7                        # hann fer 7 reiti áfram
        
        if mark > 24:         # ef það er lengra en endirinn
            mark = 24         # þá stoppar hann á endanum


        leikmaður = turn    # það er kallinn sem á að gera sem labbar
        til = mark          # hann labbar 7 reiti áfram
        
        while stöður[leikmaður] != til:                     # labba þangað til hann er kominn
            if til > stöður[leikmaður]:                     # ef hann á að fara áfram
                stöður[leikmaður] = stöður[leikmaður] + 1   # þá fer hann einn áfram
                
            else:                                           # ef hann á að fara aftur á bak
                stöður[leikmaður] = stöður[leikmaður] - 1   # þá fer hann einn aftur á bak


            #==== Uppfærir borðið ====#
                
            sýnilegur = True                       # kallinn sem á að gera sést
            led.fill(off)                          # slekkur á öllu borðinu
            
            for reitur in bombs_neg_list:          # skoðar rauðu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = red                   # gera ljósin rauð
                    
            for reitur in bombs_pos_list:          # skoðar gulu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = yellow                # gera ljósin gul
                    
            for p in [annar, turn]:                                         # fyrst einhver kall og svo sá sem á að gera
                if p != turn or sýnilegur == True:                          # ekki teikna hann sem á að gera ef hann á að vera falinn
                    if stöður[p] == 0 or stöður[p] == 24:                   # fyrsti og síðasti reiturinn eru með 3 ljós
                        led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]   # hver karl fær sitt ljós á fyrsta og síðasta reit
                        
                    else:                               # allir hinir reitirnir
                        for i in reitir[stöður[p]]:     # fara í gegnum ljósin á reitnum
                            led[i] = litir[p]           # lita ljósin í litnum hans
                            
            led.write()               # senda litina á borðið
            sleep_ms(skref_hraði)     # bíða smá svo maður sjái hann labba

    staða = mark   # hér endaði kallinn


    #==== vann einhver ====#

    # sá sem lendir á síðasta reitnum tapar og hinn vinnur

    if staða == 24:            # ef kallinn er kominn á endann
        sigurvegari = annar    # þá vinnur hinn kallinn
        break                  # og leikurinn er búinn


    #==== eru báðir á sama reit ====#

    # ef báðir lenda á sama reit fara þeir báðir aftur á byrjunarreitinn

    if stöður[0] == stöður[1] and stöður[0] != 0:          # ef báðir eru á sama reit og það er ekki byrjunin
        print('Báðir á sama reit! Báðir á byrjunarreit')   # segja að báðir fari á byrjunina
        hátalari.freq(4444)                                # velja hljóðið
        hátalari.duty(512)                                 # kveikja á hátalaranum
        sleep_ms(250)                                      # láta hann pípa í 250 ms
        hátalari.duty(0)                                   # slökkva á honum


        leikmaður = turn     # fyrst labbar kallinn sem á að gera
        til = 0              # á byrjunarreitinn
        
        while stöður[leikmaður] != til:                     # labba þangað til hann er kominn
            if til > stöður[leikmaður]:                     # ef hann á að fara áfram
                stöður[leikmaður] = stöður[leikmaður] + 1   # þá fer hann einn áfram
                
            else:                                           # ef hann á að fara aftur á bak
                stöður[leikmaður] = stöður[leikmaður] - 1   # þá fer hann einn aftur á bak


            #==== Uppfærir borðið ====#
            sýnilegur = True                       # kallinn sem á að gera sést
            led.fill(off)                          # slekkur á öllu borðinu
            
            for reitur in bombs_neg_list:          # skoðar rauðu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = red                   # gera ljósin rauð
                    
            for reitur in bombs_pos_list:          # skoðar gulu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = yellow                # gera ljósin gul
                    
            for p in [annar, turn]:                                         # fyrst einhver kall og svo sá sem á að gera
                if p != turn or sýnilegur == True:                          # ekki teikna hann sem á að gera ef hann á að vera falinn
                    if stöður[p] == 0 or stöður[p] == 24:                   # fyrsti og síðasti reiturinn eru með 3 ljós
                        led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]   # hver karl fær sitt ljós á fyrsta og síðasta reit
                        
                    else:                               # allir hinir reitirnir
                        for i in reitir[stöður[p]]:     # fara í gegnum ljósin á reitnum
                            led[i] = litir[p]           # lita ljósin í litnum hans
                            
            led.write()                # senda litina á borðið
            sleep_ms(skref_hraði)      # bíða smá svo maður sjái hann labba


        leikmaður = annar                                   # svo labbar hinn kallinn
        til = 0                                             # líka á byrjunarreitinn
        while stöður[leikmaður] != til:                     # labba þangað til hann er kominn
            if til > stöður[leikmaður]:                     # ef hann á að fara áfram
                stöður[leikmaður] = stöður[leikmaður] + 1   # þá fer hann einn áfram
                
            else:                                           # ef hann á að fara aftur á bak
                stöður[leikmaður] = stöður[leikmaður] - 1   # þá fer hann einn aftur á bak


            #==== Uppfærir borðið ====#
                
            sýnilegur = True             # kallinn sem á að gera sést
            led.fill(off)                # slekkur á öllu borðinu
            
            for reitur in bombs_neg_list:          # skoðar rauðu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = red                   # gera ljósin rauð
                    
            for reitur in bombs_pos_list:          # skoðar gulu gildrurnar
                for i in reitir[reitur]:           # og ljósin á reitnum
                    led[i] = yellow                # gera ljósin gul
                    
            for p in [annar, turn]:                                         # fyrst einhver kall og svo sá sem á að gera
                if p != turn or sýnilegur == True:                          # ekki teikna hann sem á að gera ef hann á að vera falinn
                    if stöður[p] == 0 or stöður[p] == 24:                   # fyrsti og síðasti reiturinn eru með 3 ljós
                        led[reitir[stöður[p]][ljós_á_enda[p]]] = litir[p]   # hver karl fær sitt ljós á fyrsta og síðasta reit
                        
                    else:                             # allir hinir reitirnir
                        for i in reitir[stöður[p]]:   # fara í gegnum ljósin á reitnum
                            led[i] = litir[p]         # lita ljósin í litnum hans
                            
            led.write()    # senda litina á borðið

            sleep_ms(skref_hraði)      # bíða smá svo maður sjái hann labba

        staða = 0     # nú er kallinn á byrjunarreitnum


    #==== hver á að gera næst ====#

    # ef kallinn lendir á rauðri gildru má hann gera aftur

    if staða in bombs_neg_list:                # ef kallinn lenti á rauðri gildru
        print('Rauð gildra! Kastaðu aftur')    # þá má hann gera aftur
        hátalari.freq(4444)                    # velja hljóðið
        hátalari.duty(512)                     # kveikja á hátalaranum
        sleep_ms(250)                          # láta hann pípa í 250 ms
        hátalari.duty(0)                       # slökkva á honum

    else:                      # ef hann lenti ekki á rauðri gildru
        turn = annar           # þá á hinn kallinn að gera

    if turn == player1:            # ef P1 á að gera næst
        print('P1 á leik')         # segja að P1 eigi leik
        
    else:                          # ef P2 á að gera næst
        print('P2 á leik')         # segja að P2 eigi leik


#==================================================================================================#
#==== Leikurinn er búinn ====#

if sigurvegari == player1:       # ef P1 vann
    print('P1 vann!')            # segja að P1 hafi unnið
    
else:                            # ef P2 vann
    print('P2 vann!')            # segja að P2 hafi unnið


#==== sigurlag ====#

nótur = [523, 659, 784, 1047]    # hljóðin í sigurlaginu

for nóta in nótur:           # fara í gegnum allar nóturnar
    hátalari.freq(nóta)      # velja hljóðið
    hátalari.duty(512)       # kveikja á hátalaranum
    sleep_ms(150)            # láta hann spila í 150 ms
    
hátalari.duty(0)     # slökkva á hátalaranum


#==== allt blikkar í lit sigurvegarans ====#

for i in range(6):                       # blikka 6 sinnum
    led.fill(litir[sigurvegari])         # allt borðið í lit sigurvegarans
    led.write()                          # senda litina á borðið
    np.fill(litir[sigurvegari])          # öll rúllettan í lit sigurvegarans
    np.write()                           # senda litina á rúllettuna
    sleep_ms(300)                        # bíða smá
    
    led.fill(off)          # slökkva á öllu borðinu
    led.write()            # senda það á borðið
    np.fill(off)           # slökkva á allri rúllettunni
    np.write()             # senda það á rúllettuna
    sleep_ms(300)          # bíða smá


led.fill(litir[sigurvegari])     # í lokin er allt borðið í lit sigurvegarans
led.write()                      # senda litina á borðið
np.fill(litir[sigurvegari])      # og öll rúllettan líka
np.write()                       # senda litina á rúllettuna






