class Personagem:
    def __init__(self, velocidade, vida):
        self.velocidade = velocidade
        self.vida = vida


    def atualizar_vida(self, pontos):
        self.vida += pontos

    def atualizar_velocidade(self, incremento):
        self.velocidade += incremento
        
meu_personagem = Personagem(velocidade=0, vida=0)