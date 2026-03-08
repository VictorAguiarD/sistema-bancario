class Passaro:
    def __init__(self):
        self.voar()
        
    
    def voar(self):
        print("Voando")

class Pardal(Passaro):
    def __init__(self):
        super().__init__()
        print("Pardal está voando")

class Aguia(Passaro):
    def voar(self):
        print("Aguia voando alto e rápido")

class Avestruz(Passaro):
    def voar(self):
        print("Avestruz não voa")

passaros = [Pardal() , Aguia(), Avestruz()]

for p in passaros:
    p.voar()