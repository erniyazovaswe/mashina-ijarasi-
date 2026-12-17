 # Mashinalardin atı hám 1 kunlik bahası
mashinalar = {"Cobalt": 30, "Nexia": 25, "Malibu": 60}

#Klient balans
balans = 200

#Menyudi ekranga shigariw
def menyudi_korsetiw():
    print("\n===== MASHINA IJARASI =====")
    print("1. Mashinalardı kóriw")
    print("2. Mashina ijaraǵa alıw")
    print("3. Balansdı kóriw")
    print("4. Shıǵıw")

#Mashinalar dizimin korsetiw
def mashinalardi_korsetiw():
        print("\nMashinalar dizimi:")
        for at, baha in mashinalar.items():
            print(at, "-", baha, "dollar / kun")

#Ijara bahasin esaplaw
def bahani_esaplaw(mashina):
    kun = int(input("Neshe kúnge alasız? "))
    uliwma_baha = mashinalar[mashina] * kun
    print("Ulıwma baha:", uliwma_baha, "dollar")
    return uliwma_baha

#Mashinani ijaraga beriw
def ijara_alıw(balans):
    mashinalardi_korsetiw()
    mashina = input("Mashina atın kiritiń: ")
    
    if mashina not in mashinalar:
        print("Bunday mashina joq!")
        return balans
        
    uliwma_baha = bahani_esaplaw(mashina)
    if balans >= uliwma_baha:
        balans = balans - uliwma_baha
        print("Mashina ijaraǵa alındı!")
    else:
         print("Mablag' jetkilikli emes!")
         return balans

#Klient balanisin korsetiw
def balansdı_korsetiw(balans):
    print("Qalǵan balans:", balans, "dollar")

while True:
    try:
        menyudi_korsetiw()
        tanlaw = int(input("Tanlawdı kiritiń: "))
        if tanlaw == 1:
           mashinalardi_korsetiw()
        elif tanlaw == 2:
            balans = ijara_alıw(balans)
        elif tanlaw == 3:
            balansdı_korsetiw(balans)
        elif tanlaw == 4:
            print("Xayr!")
            break
        else:
             print("Bunday amal joq!")
    except ValueError:
        print("Qáte! Tek san kiritiń.")
            
                            
