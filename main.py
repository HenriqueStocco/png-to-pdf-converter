#!/usr/bin/env python3
"""
Ferramenta de conversão de arquivos PNG para PDF
Autor: Criado para conversão em lote de imagens
Uso: python3 png2pdf.py /caminho/para/pasta
"""

import os
import sys
from pathlib import Path
from PIL import Image

def validar_caminho(caminho):
    """
    Valida se o caminho fornecido existe e é um diretório.
    
    Args:
        caminho (str): Caminho do diretório a ser validado
        
    Returns:
        Path: Objeto Path se válido
        
    Raises:
        SystemExit: Se o caminho for inválido
    """
    pasta = Path(caminho)
    
    # Verifica se o caminho existe
    if not pasta.exists():
        print(f"❌ Erro: O caminho '{caminho}' não existe.")
        sys.exit(1)
    
    # Verifica se é um diretório
    if not pasta.is_dir():
        print(f"❌ Erro: '{caminho}' não é um diretório.")
        sys.exit(1)
    
    return pasta


def listar_arquivos_png(pasta):
    """
    Lista todos os arquivos PNG no diretório.
    
    Args:
        pasta (Path): Diretório onde procurar arquivos PNG
        
    Returns:
        list: Lista de objetos Path para arquivos PNG encontrados
    """
    # Busca arquivos com extensão .png (case-insensitive)
    arquivos_png = sorted(pasta.glob('*.[pP][nN][gG]'))
    return arquivos_png


def converter_png_para_pdf(arquivo_png):
    """
    Converte um arquivo PNG individual para PDF.
    
    Args:
        arquivo_png (Path): Caminho do arquivo PNG
        
    Returns:
        bool: True se a conversão foi bem-sucedida, False caso contrário
    """
    try:
        # Abre a imagem PNG
        imagem = Image.open(arquivo_png)
        
        # Converte para RGB se necessário (PDFs não suportam RGBA diretamente)
        if imagem.mode in ('RGBA', 'LA', 'P'):
            # Cria um fundo branco
            fundo = Image.new('RGB', imagem.size, (255, 255, 255))
            
            # Se a imagem tem canal alpha, faz a composição
            if imagem.mode == 'RGBA' or imagem.mode == 'LA':
                fundo.paste(imagem, mask=imagem.split()[-1])  # Usa o canal alpha como máscara
            else:
                # Para modo 'P' (palette), converte diretamente
                fundo.paste(imagem.convert('RGB'))
            
            imagem = fundo
        elif imagem.mode != 'RGB':
            # Para outros modos, converte diretamente para RGB
            imagem = imagem.convert('RGB')
        
        # Define o nome do arquivo PDF (substitui extensão .png por .pdf)
        arquivo_pdf = arquivo_png.with_suffix('.pdf')
        
        # Salva como PDF
        # resolution: define DPI (dots per inch) para manter qualidade
        imagem.save(arquivo_pdf, 'PDF', resolution=100.0)
        
        # Fecha a imagem para liberar memória
        imagem.close()
        
        return True
        
    except Exception as e:
        print(f"  ⚠️  Erro ao converter '{arquivo_png.name}': {e}")
        return False


def exibir_ajuda():
    """
    Exibe instruções de uso da ferramenta.
    """
    print("""
┌─────────────────────────────────────────────────────┐
│     Conversor PNG → PDF (Processamento em Lote)    │
└─────────────────────────────────────────────────────┘

USO:
    python3 png2pdf.py /caminho/para/pasta

DESCRIÇÃO:
    Converte todos os arquivos PNG de uma pasta para PDF.
    Os arquivos PDF são salvos na mesma pasta dos originais.

EXEMPLOS:
    python3 png2pdf.py ~/Imagens/scans
    python3 png2pdf.py /home/usuario/Documentos/fotos
    python3 png2pdf.py .

NOTAS:
    • Mantém os arquivos PNG originais
    • Cria arquivos PDF com o mesmo nome
    • Processa até ~300 imagens por execução
    • Suporta transparência (converte para fundo branco)
    """)


def main():
    """
    Função principal que coordena a conversão de arquivos.
    """
    # Verifica se foi passado um argumento
    if len(sys.argv) != 2:
        exibir_ajuda()
        sys.exit(1)
    
    # Verifica se o usuário pediu ajuda
    if sys.argv[1] in ['-h', '--help', 'help']:
        exibir_ajuda()
        sys.exit(0)
    
    # Obtém o caminho da pasta do argumento
    caminho_pasta = sys.argv[1]
    
    print("┌─────────────────────────────────────────────────────┐")
    print("│     Conversor PNG → PDF (Processamento em Lote)    │")
    print("└─────────────────────────────────────────────────────┘\n")
    
    # Valida o caminho
    pasta = validar_caminho(caminho_pasta)
    print(f"📁 Pasta: {pasta.absolute()}")
    
    # Lista todos os arquivos PNG
    arquivos_png = listar_arquivos_png(pasta)
    
    # Verifica se há arquivos para processar
    if not arquivos_png:
        print("\n⚠️  Nenhum arquivo PNG encontrado na pasta.")
        sys.exit(0)
    
    total = len(arquivos_png)
    print(f"📊 Encontrados: {total} arquivo(s) PNG\n")
    
    # Confirma antes de processar muitos arquivos
    if total > 50:
        resposta = input(f"⚠️  Processar {total} arquivos? (s/N): ").strip().lower()
        if resposta not in ['s', 'sim', 'y', 'yes']:
            print("❌ Operação cancelada.")
            sys.exit(0)
        print()
    
    # Processa cada arquivo
    print("🔄 Convertendo arquivos...\n")
    
    sucesso = 0
    falhas = 0
    
    for i, arquivo in enumerate(arquivos_png, 1):
        # Exibe progresso
        print(f"[{i:3d}/{total}] {arquivo.name}...", end=' ')
        
        # Converte o arquivo
        if converter_png_para_pdf(arquivo):
            print("✅")
            sucesso += 1
        else:
            falhas += 1
    
    # Exibe resumo final
    print("\n" + "─" * 53)
    print(f"✅ Convertidos com sucesso: {sucesso}")
    if falhas > 0:
        print(f"❌ Falhas: {falhas}")
    print(f"📂 PDFs salvos em: {pasta.absolute()}")
    print("─" * 53)


# Ponto de entrada do programa
if __name__ == "__main__":
    main()
