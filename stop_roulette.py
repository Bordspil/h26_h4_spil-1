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
