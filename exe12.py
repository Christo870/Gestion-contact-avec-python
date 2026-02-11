#gestion de contact
contacts=[]
while True:
    print("\n 1.ajouter")
    print("\n 2.afficher")
    print("\n 3.supprimer")
    print("\n 4.quittez")
    choix=input(" choix : ")

    if choix=="1":
          nom=input("le nom : ")
          contacts.append(nom)
    elif choix=="2":
         if len(contacts)==0:
          print("aucun contact")
         else:
          for contact in contacts:
              print(contact)
    elif choix=="3":
        nom=input("le contact a supprimer : ")
        if nom in contacts:
            contacts.remove(nom)
            print("contact suprimer")
        else:
            print("contact non trouver")          
    elif choix=="4":
        print("fin du programme")
        break 
    else:
        print("choix invalide")       





        




