from pathlib import Path
import pygame


class TrilhaDinamica:
    """Dez camadas da mesma música; a vida controla apenas os volumes."""

    def __init__(self, volume=0.8):
        self.volume = max(0.0, min(1.0, volume))
        self.faixas = []
        self.canais = []
        self.volumes = [0.0] * 10
        self.ativa = False
        self.disponivel = False
        pasta = Path(__file__).resolve().parent / 'faixas'
        arquivos = sorted(pasta.glob('*.mp3'))
        try:
            if len(arquivos) != 10:
                raise ValueError('A trilha precisa de exatamente 10 MP3.')
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
            pygame.mixer.set_num_channels(max(16, pygame.mixer.get_num_channels()))
            self.faixas = [pygame.mixer.Sound(str(a)) for a in arquivos]
            # Cada arquivo deve ocupar exatamente a mesma quantidade de PCM.
            if len({len(f.get_raw()) for f in self.faixas}) != 1:
                raise ValueError('As faixas têm durações decodificadas diferentes.')
            pygame.mixer.set_reserved(10)
            self.canais = [pygame.mixer.Channel(i) for i in range(10)]
            self.disponivel = True
        except (pygame.error, OSError, ValueError) as erro:
            self.faixas = []
            print(f'Trilha indisponível: {erro}')

    @staticmethod
    def quantidade(vida):
        return min(10, max(1, int(vida) // 10 + 1))

    def iniciar(self, vida=100):
        if not self.disponivel:
            return
        self.parar()
        quantidade = self.quantidade(vida)
        self.volumes = [self.volume if i < quantidade else 0.0 for i in range(10)]
        # Todas as faixas começam juntas, inclusive as inaudíveis.
        # O volume do Sound é aplicado antes do play para impedir vazamentos.
        for faixa in self.faixas:
            faixa.set_volume(0.0)
        for canal, faixa in zip(self.canais, self.faixas):
            canal.play(faixa, loops=-1)
        for canal, faixa, volume in zip(self.canais, self.faixas, self.volumes):
            canal.set_volume(volume)
            faixa.set_volume(1.0)
        self.ativa = True

    def atualizar(self, vida, dt):
        if not self.ativa:
            return
        quantidade = self.quantidade(vida)
        # Transição curta para evitar cortes abruptos ao ganhar/perder vida.
        passo = max(0.0, dt) * self.volume / 0.22
        for i, canal in enumerate(self.canais):
            alvo = self.volume if i < quantidade else 0.0
            atual = self.volumes[i]
            if atual < alvo:
                atual = min(alvo, atual + passo)
            elif atual > alvo:
                atual = max(alvo, atual - passo)
            if atual != self.volumes[i]:
                self.volumes[i] = atual
                canal.set_volume(atual)

    def parar(self):
        for canal in self.canais:
            canal.stop()
        self.ativa = False
