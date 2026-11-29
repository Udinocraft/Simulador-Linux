import time
from datetime import datetime
from zoneinfo import ZoneInfo


class Relogio:
    def executar(self):
        print("---- RELOGIO ----")
        print("Pressione CTRL+C para parar e voltar.")
        fuso_brasilia = ZoneInfo("America/Sao_Paulo")
        try:
            while True:
                agora = datetime.now(fuso_brasilia)
                hora_formatada = agora.strftime("%d/%m/%Y %H:%M:%S")
                print(f"\rHorário de Brasília: {hora_formatada}", end="", flush=True)
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nRelógio encerrado com sucesso!")