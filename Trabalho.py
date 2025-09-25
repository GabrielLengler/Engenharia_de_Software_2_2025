# ------------------------
# Subject (Sujeito)
# ------------------------
class CanalYouTube:
    def _init_(self, nome):
        self.nome = nome
        self.observers = []

    def inscrever(self, usuario):
        self.observers.append(usuario)
        print(f"{usuario.nome} ativou o sininho no {self.nome} 🔔")

    def desinscrever(self, usuario):
        self.observers.remove(usuario)
        print(f"{usuario.nome} desativou o sininho ❌")

    def upload_video(self, titulo):
        print(f"\n📢 {self.nome} postou um novo vídeo: {titulo}")
        self.notify(titulo)

    def notify(self, titulo):
        for obs in self.observers:
            obs.update(self.nome, titulo)

# ------------------------
# Observer (Observador)
# ------------------------
class Usuario:
    def _init_(self, nome):   # corrigido aqui
        self.nome = nome

    def update(self, canal, titulo):
        print(f"🔔 {self.nome} recebeu notificação: '{titulo}' do {canal}")

canal = CanalYouTube("Canal Legal")

u1 = Usuario("João")
u2 = Usuario("Maria")

canal.inscrever(u1)
canal.inscrever(u2)

canal.upload_video("Aprendendo Padrão Observer na prática")

canal.desinscrever(u1)  # João desativa o sininho

canal.upload_video("Python para iniciantes")