import secrets
import string


class GeradorSenha:
    @staticmethod
    def gerar(tamanho=12):
        caracteres = string.ascii_letters + string.digits + string.punctuation
        return ''.join(secrets.choice(caracteres) for _ in range(tamanho))

    @staticmethod
    def eh_segura(senha):
        tem_minuscula = any(c.islower() for c in senha)
        tem_maiuscula = any(c.isupper() for c in senha)
        tem_digito = any(c.isdigit() for c in senha)
        tem_especial = any(c in string.punctuation for c in senha)
        tamanho_ok = len(senha) >= 12
        return all([tem_minuscula, tem_maiuscula, tem_digito, tem_especial, tamanho_ok])

    @classmethod
    def gerar_senha_segura(cls, tamanho=12):
        print("Vamos gerar sua senha segura antes de tudo...")
        tentativas = 0
        while True:
            tentativas += 1
            senha = cls.gerar(tamanho)
            if cls.eh_segura(senha):
                print(f"Senha segura gerada após {tentativas} tentativa(s).")
                return senha
            print(f"Tentativa {tentativas}: senha '{senha}' não é segura, gerando outra...")