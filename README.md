# 🔄 PNG para PDF - Conversor em Lote

Ferramenta CLI simples e rápida para converter múltiplos arquivos PNG para PDF.

## 📋 Pré-requisitos

- Python 3.6 ou superior
- Biblioteca Pillow (PIL)

## 🚀 Instalação

### 1. Instalar a biblioteca Pillow

```bash
pip install Pillow --break-system-packages
```

Ou, se preferir usar pip sem a flag:

```bash
python3 -m pip install --user Pillow
```

### 2. Baixar o script

Salve o arquivo `png2pdf.py` em algum local do seu sistema.

### 3. Tornar executável (opcional)

```bash
chmod +x png2pdf.py
```

## 📖 Uso

### Sintaxe básica

```bash
python3 png2pdf.py /caminho/para/pasta
```

### Exemplos

```bash
# Converter PNGs da pasta atual
python3 png2pdf.py .

# Converter PNGs de uma pasta específica
python3 png2pdf.py ~/Documentos/scans

# Converter PNGs de caminho absoluto
python3 png2pdf.py /home/usuario/imagens/fotos
```

### Ver ajuda

```bash
python3 png2pdf.py --help
```

## ✨ Características

✅ **Rápido**: Processa ~300 imagens em segundos  
✅ **Leve**: Usa pouca memória RAM  
✅ **Seguro**: Mantém os arquivos PNG originais  
✅ **Inteligente**: Converte transparência para fundo branco  
✅ **Simples**: Interface CLI clara com barra de progresso  
✅ **Robusto**: Tratamento de erros para arquivos corrompidos  

## 🎯 Casos de Uso

- Digitalização de documentos em lote
- Conversão de screenshots
- Preparação de imagens para impressão
- Arquivamento de documentos digitais
- Processamento de scans de livros/revistas

## ⚙️ Como Funciona

1. **Validação**: Verifica se a pasta existe
2. **Busca**: Lista todos os arquivos PNG (case-insensitive)
3. **Conversão**: Para cada PNG:
   - Abre a imagem
   - Converte modo de cor se necessário (RGBA → RGB)
   - Salva como PDF na mesma pasta
4. **Relatório**: Exibe resumo com sucessos/falhas

## 🔧 Detalhes Técnicos

### Conversão de Transparência

Imagens PNG com transparência (canal alpha) são convertidas para RGB com fundo branco:

```
PNG (RGBA) → Composição em fundo branco → PDF (RGB)
```

### Modos de Cor Suportados

- RGB ✅ (direto)
- RGBA ✅ (remove alpha, fundo branco)
- LA ✅ (grayscale com alpha)
- P ✅ (palette)
- L, 1, etc. ✅ (converte para RGB)

### Performance

- **Memória**: ~10-50 MB para 300 imagens médias
- **Velocidade**: ~2-10 imagens/segundo (depende do tamanho)
- **CPU**: Usa 1 core (single-threaded)

## 🐛 Solução de Problemas

### Erro: "Pillow não encontrado"

```bash
pip install Pillow --break-system-packages
```

### Erro: "Permissão negada"

```bash
chmod +x png2pdf.py
```

Ou execute com:

```bash
python3 png2pdf.py /caminho
```

### Imagens não encontradas

- Verifique se os arquivos têm extensão `.png` (ou `.PNG`)
- Certifique-se de estar no diretório correto

## 📊 Exemplo de Saída

```
┌─────────────────────────────────────────────────────┐
│     Conversor PNG → PDF (Processamento em Lote)    │
└─────────────────────────────────────────────────────┘

📁 Pasta: /home/usuario/scans
📊 Encontrados: 5 arquivo(s) PNG

🔄 Convertendo arquivos...

[  1/5] documento_001.png... ✅
[  2/5] documento_002.png... ✅
[  3/5] documento_003.png... ✅
[  4/5] documento_004.png... ✅
[  5/5] documento_005.png... ✅

─────────────────────────────────────────────────────
✅ Convertidos com sucesso: 5
📂 PDFs salvos em: /home/usuario/scans
─────────────────────────────────────────────────────
```

## 🎓 Aprendizado

O código está totalmente comentado em português para facilitar o estudo. Principais conceitos:

- Manipulação de arquivos com `pathlib`
- Processamento de imagens com PIL/Pillow
- Interface CLI com `sys.argv`
- Tratamento de exceções
- Conversão de modos de cor
- Gerenciamento de memória

## 📝 Licença

Este código é fornecido como está para uso educacional e prático.

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas!
