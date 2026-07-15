# Importa a biblioteca de síntese de voz
import pyttsx3

# Importa o Tkinter para abrir a janela de seleção de arquivos
from tkinter import Tk, filedialog

# Importa a biblioteca que lê arquivos PDF
from pypdf import PdfReader

# Importa a biblioteca que lê arquivos do Word (.docx)
from docx import Document

# Importa funções para trabalhar com arquivos e extensões
import os


# ============================
# JANELA PARA ESCOLHER O ARQUIVO
# ============================

# Cria a janela do Tkinter
Tk().withdraw()

# Abre uma janela para o usuário escolher um arquivo
arquivo = filedialog.askopenfilename(
    title="Escolha um arquivo"
)

# Se nenhum arquivo for escolhido, encerra o programa
if not arquivo:
    print("Nenhum arquivo foi selecionado.")
    exit()


# ============================
# CONFIGURAÇÃO DA VOZ
# ============================

# Cria o mecanismo de voz
engine = pyttsx3.init()

# Define a velocidade da fala
# Quanto maior o número, mais rápido fala
engine.setProperty("rate", 125)

# Define o volume
# Vai de 0.0 até 1.0
engine.setProperty("volume", 1.0)


# ============================
# ESCOLHA DA VOZ
# ============================

# Obtém todas as vozes disponíveis no computador
voices = engine.getProperty("voices")

# Se houver mais de uma voz...
if len(voices) > 1:

    # Usa a segunda voz
    # Geralmente é feminina (depende do Windows)
    engine.setProperty("voice", voices[3].id)

else:

    # Caso exista apenas uma voz
    engine.setProperty("voice", voices[0].id)


# Variável onde será armazenado todo o texto do arquivo
texto = ""


# ============================
# DESCOBRE O TIPO DO ARQUIVO
# ============================

# Pega somente a extensão do arquivo
# Exemplo:
# documento.pdf  -> .pdf
# texto.txt      -> .txt
# trabalho.docx  -> .docx
extensao = os.path.splitext(arquivo)[1].lower()


# ============================
# LEITURA DOS ARQUIVOS
# ============================

try:

    # ------------------------
    # Arquivo TXT
    # ------------------------
    if extensao == ".txt":

        # Abre o arquivo para leitura
        with open(arquivo, "r", encoding="utf-8") as f:

            # Lê todo o conteúdo
            texto = f.read()


    # ------------------------
    # Arquivo PDF
    # ------------------------
    elif extensao == ".pdf":

        # Abre o PDF
        reader = PdfReader(arquivo)

        # Percorre todas as páginas
        for pagina in reader.pages:

            # Extrai o texto da página
            conteudo = pagina.extract_text()

            # Se encontrou texto...
            if conteudo:

                # Adiciona esse texto à variável
                texto += conteudo + "\n"


    # ------------------------
    # Arquivo DOCX
    # ------------------------
    elif extensao == ".docx":

        # Abre o documento do Word
        doc = Document(arquivo)

        # Percorre todos os parágrafos
        for paragrafo in doc.paragraphs:

            # Junta todos os parágrafos
            texto += paragrafo.text + "\n"


    # ------------------------
    # Outro tipo de arquivo
    # ------------------------
    else:

        print("Tipo de arquivo não suportado.")
        exit()


    # ============================
    # LEITURA EM VOZ ALTA
    # ============================

    # Verifica se existe texto no arquivo
    if texto.strip():

        print("Lendo o arquivo...")

        # Coloca o texto na fila de leitura
        engine.say(texto)

        # Faz o computador falar
        engine.runAndWait()

    else:

        print("O arquivo não contém texto.")


# ============================
# TRATAMENTO DE ERROS
# ============================

# Caso aconteça algum erro
except Exception as erro:

    print("Erro ao abrir o arquivo.")

    # Mostra qual foi o erro
    print(erro)