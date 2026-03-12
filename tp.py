from abc import ABC, abstractmethod
class Boisson(ABC):
    
    @abstractmethod
    def cout(self):
        pass
    
    @abstractmethod
    def description(self):
        pass
    #la methode add pour la combinaison des boissons
    def __add__(self, other):
        description2 = self.description() + " + " + other.description()
        prix2 = self.cout() + other.cout()
        return BoissonCombine(description2, prix2)
    
class Cafe(Boisson):
    def cout(self):
        return 2.0
    def description(self):
        return "Cafe simple"
    
class The(Boisson):
    def cout(self):
        return 1.5
    def description(self):
        return "The"
            
boisson = Cafe()

print(boisson.description())
print(boisson.cout())


boisson = The()  
print(boisson.description())
print(boisson.cout())


class DecorateurBoisson(Boisson):
    def __init__(self,boisson):
        self._boisson =boisson
#ajout de lait
class Lait(DecorateurBoisson):
    
    def cout(self):
        return self._boisson.cout() +0.5
    def description(self):
        return self._boisson.description()+", lait"
 
 #ajout de sucre   
class Sucre(DecorateurBoisson):
     
     def cout(self):
         return self._boisson.cout() +0.2
     def description(self):
         return self._boisson.description()+", sucre"
     
#exemple pour laitSucre:
boisson = Cafe()
boisson =Lait(boisson)
boisson =Sucre(boisson)

print(boisson.description())
print(boisson.cout())

#partie 4:
class BoissonCombine(Boisson):
    def __init__(self, description, prix):
        self._desc = description
        self._prix = prix
        
    def cout(self):
        return self._prix
        
    def description(self):
        return self._desc
    
#exemple d'un menu:
menu = Cafe() + The() 
print(menu.description())    
print(menu.cout())            

#partie 5:
from dataclasses import dataclass

@dataclass
class Client:
    nom: str
    numero: int
    points_fidelite: int
 #exemple d'une cliente:
Client("Hajar", 1, 10)  
     
#partie 6:
#ajout d'un ingredient :Caramel
class Caramel(DecorateurBoisson):
    
    def cout(self):
        return self._boisson.cout()+ 0.3
    def description(self):
        return self._boisson.description()+", Caramel"
boisson = Cafe()
boisson = Caramel(boisson)
print(boisson.description())
print(boisson.cout())

#methode d'affichage d'une commande 
boisson = Cafe()
boisson = Lait(boisson)
boisson = Sucre(boisson)
print("Commande:",boisson.description())
print("Prix:",boisson.cout(),"€ ")

#partie 7:
#class Commande:
class Commande:
    def __init__(self, client:Client):
        self.client = client
        self.boissons =[]
    def ajouter_boisson(self, boisson):
        self.boissons.append(boisson)
    def prix_total(self):
        total = 0
        for boisson in self.boissons:
            total += boisson.cout()
        return total   
    
#class CommandeSurPlace :
class CommandeSurPlace (Commande):
    
    def AfficherInfos(self):
      print("Commande sur place:")  
      print(f"Client:", self.client.nom)    
      print("les boissons demandées:")
      for boisson in self.boissons:
            print(f" _ ", boisson.description())
      print("le prix total de commande:", self.prix_total() ,"€")
      
#class CommandeEmporter  
class CommandeEmporter (Commande):
    
    def AfficherInfos(self):
      print("Commande emporter: ")  
      print(f"Client:", self.client.nom)    
      print("les boissons demandées:")
      for boisson in self.boissons:
            print(f" _ ", boisson.description())
      print("le prix total de commande:", self.prix_total() ,"€")    
      
       
#class Fidelite:
class Fidelite:
    def ajouter_points(self, client, montant):
        # 20.5€ devient 20 points
        points_gagnes = int(montant) 
        client.points_fidelite = client.points_fidelite + points_gagnes      
        
# class CommandeFidele       
class CommandeFidele(CommandeSurPlace, Fidelite):
    def valider(self):
        prix = self.prix_total()
        
        self.ajouter_points(self.client, prix)
        
        print("Commande validée et points ajoutés !")  
        print(f"Nouveau solde de points : ", self.client.points_fidelite)      
        
        
#Test de systeme:
# 1. Créer un client
moi = Client("Hajar", 1, 0)

# 2. Créer plusieurs boissons 
b1 = Cafe() 
b1 = Lait(b1)  

b2 = Sucre(The())

# 3. Créer une commande
ma_commande = CommandeFidele(moi)

# 4. Ajouter les boissons à la commande
ma_commande.ajouter_boisson(b1)
ma_commande.ajouter_boisson(b2)

# 5. Afficher le contenu de la commande
ma_commande.AfficherInfos()

# 6. Valider 
ma_commande.valider()

