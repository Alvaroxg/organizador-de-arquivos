# ==========================================================
#  Organizador de Arquivos
#  Meu primeiro projeto em Python!
#
#  O que ele faz: pega uma pasta bagunçada (tipo a de Downloads)
#  e separa os arquivos em subpastas por tipo (Imagens, Documentos, etc).
# ==========================================================

# "import" traz ferramentas prontas que já vêm com o Python.
# pathlib é a forma moderna de lidar com pastas e arquivos.
# shutil serve pra mover arquivos de lugar.
from pathlib import Path
import shutil


# Aqui a gente cria um "dicionário": uma lista de correspondências.
# À esquerda, o nome da subpasta. À direita, os tipos de arquivo que
# vão pra dentro dela. Você pode adicionar mais tipos depois!
CATEGORIAS = {
    "Imagens":     [".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"],
    "Documentos":  [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos":      [".mp4", ".mov", ".avi", ".mkv"],
    "Musicas":     [".mp3", ".wav", ".flac"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programas":   [".exe", ".msi", ".deb"],
}


def descobrir_categoria(extensao):
    """Recebe a extensão de um arquivo (ex: '.png') e devolve
    o nome da pasta certa para ele (ex: 'Imagens').
    Se não conhecer o tipo, joga em 'Outros'."""
    for categoria, extensoes in CATEGORIAS.items():
        if extensao.lower() in extensoes:
            return categoria
    return "Outros"


def organizar(caminho_da_pasta, modo):
    """Função principal: percorre a pasta e move cada arquivo
    para a subpasta correta."""

    # Transforma o texto do caminho em algo que o Python entende como pasta.
    pasta = Path(caminho_da_pasta)

    # Verificação de segurança: a pasta existe mesmo?
    if not pasta.exists():
        print(f"❌ A pasta '{caminho_da_pasta}' não existe. Confira o caminho.")
        return

    print(f"📂 Organizando: {pasta}\n")

    contador = 0  # vamos contar quantos arquivos foram movidos

    # pasta.iterdir() lista tudo que está dentro da pasta.
    for arquivo in pasta.iterdir():

        # Se for uma pasta (e não um arquivo), pula pra próxima.
        if arquivo.is_dir():
            continue

        # arquivo.suffix é a extensão (ex: '.pdf'). Se não tiver, pula.
        if arquivo.suffix == "":
            continue

        categoria = descobrir_categoria(arquivo.suffix)

        # Monta o caminho da subpasta de destino (ex: Downloads/Imagens).
        pasta_destino = pasta / categoria

        # Cria a subpasta se ela ainda não existir.
        pasta_destino.mkdir(exist_ok=True)

        # Move o arquivo para dentro da subpasta.
     
        if modo == "s":
            print("Simulado realizados")   # aqui você escreve a mensagem do que SERIA feito, sem mover
        else:
            shutil.move(str(arquivo), str(pasta_destino / arquivo.name))

        print(f"  ✅ {arquivo.name}  →  {categoria}/")
        contador += 1

    print(f"\n🎉 Pronto! {contador} arquivo(s) organizado(s).")


# Este bloco só roda quando você executa o arquivo diretamente.
# É a "porta de entrada" do programa.
if __name__ == "__main__":
    print("=== Organizador de Arquivos ===\n")

   # input() pergunta algo pra você no terminal e espera você digitar.
    caminho = input("Digite o caminho da pasta que quer organizar: ")
    modo = input("Só simular ? (s/n)")

    organizar(caminho, modo)  