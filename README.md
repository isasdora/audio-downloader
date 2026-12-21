# Audio Downloader

Aplicação desktop desenvolvida em Python com interface gráfica (Tkinter) para baixar o áudio de vídeos a partir de uma URL, permitindo escolher a pasta de destino e o formato do arquivo.

## Interface

![Interface do Audio Downloader](screenshots/interface.png)

## Funcionalidades

- Download de áudio a partir de uma URL.
- Seleção da pasta de destino.
- Escolha entre os formatos Original, MP3 e WAV.
- Indicador de progresso durante o download.
- Mensagens de sucesso e tratamento de erros.

## Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento.
- **Tkinter:** criação da interface gráfica.
- **yt-dlp:** biblioteca responsável por realizar os downloads.
- **FFmpeg:** ferramenta utilizada para converter o áudio para MP3 ou WAV.

## Requisitos

Antes de executar o projeto, é necessário instalar:

### 1. Python

Baixe e instale o Python:

https://www.python.org/downloads/

Durante a instalação no Windows, marque a opção **Add Python to PATH**.

Para verificar se a instalação foi concluída, abra o PowerShell e execute:

```powershell
python --version
```

### 2. FFmpeg

O FFmpeg é necessário para converter os arquivos baixados para MP3 ou WAV.

1. Acesse a página de downloads: https://ffmpeg.org/download.html
2. Na seção de Windows, escolha uma compilação disponível, como a do Gyan.dev: https://www.gyan.dev/ffmpeg/builds/
3. Baixe a versão **essentials**.
4. Extraia o arquivo em uma pasta, por exemplo: `C:\ffmpeg`.
5. Adicione a pasta `bin` do FFmpeg ao PATH do Windows. Exemplo: `C:\ffmpeg\bin`.
6. Feche e abra novamente o PowerShell.

Verifique se o FFmpeg e o FFprobe estão disponíveis:

```powershell
ffmpeg -version
ffprobe -version
```

Se os dois comandos exibirem informações de versão, a instalação está funcionando.

## Como executar o projeto

### 1. Baixe o repositório

Clone o projeto:

```bash
git clone https://github.com/SEU-USUARIO/audio-downloader.git
```

Ou baixe o ZIP do repositório pelo GitHub e extraia os arquivos.

### 2. Acesse a pasta do projeto

```bash
cd audio-downloader
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Se estiver usando o Prompt de Comando (CMD):

```cmd
venv\Scripts\activate.bat
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
python app.py
```

A interface gráfica será aberta e estará pronta para uso.

## Formatos de áudio

A aplicação disponibiliza três opções:

### Original

Baixa o áudio na melhor qualidade disponível na fonte, sem solicitar uma conversão para outro formato.

- Preserva o formato de áudio disponibilizado pelo site.
- Pode gerar arquivos como WebM, M4A ou outros formatos, dependendo da fonte.
- Não exige conversão pelo FFmpeg.

### MP3

Baixa o áudio e converte o arquivo para MP3.

- Formato bastante compatível com celulares, computadores e reprodutores de música.
- Utiliza compressão com perda de qualidade.
- Geralmente ocupa menos espaço que um arquivo WAV.
- Requer FFmpeg instalado e configurado corretamente.

### WAV

Baixa o áudio e converte o arquivo para WAV.

- Formato de áudio geralmente sem compressão.
- Adequado para edição e processamento de áudio em programas como Audacity.
- Ocupa mais espaço de armazenamento que MP3.
- Requer FFmpeg instalado e configurado corretamente.

**Qual formato escolher?**

| Formato | Melhor utilização |
|---|---|
| Original | Manter o formato disponibilizado pela fonte |
| MP3 | Ouvir e compartilhar arquivos com facilidade |
| WAV | Editar e processar áudio em programas como Audacity |

**Observação:** converter um arquivo para WAV não recupera informações de áudio que já foram perdidas durante uma compressão anterior.

## Estrutura do projeto

```text
audio-downloader/
│
├── screenshots/
│   └── interface.png
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Solução de problemas

**Erro: `ffmpeg not found`**

Verifique se o FFmpeg está instalado e se a pasta `bin` foi adicionada ao PATH. Depois, reinicie o terminal e execute novamente:

```powershell
ffmpeg -version
ffprobe -version
```

**Erro: `HTTP Error 403: Forbidden`**

Esse erro indica que a fonte recusou a solicitação de download. Pode ocorrer por restrições do site, indisponibilidade do conteúdo ou mecanismos de proteção. Não significa necessariamente que o formato escolhido esteja incorreto.

**Erro ao importar o arquivo no Audacity**

Se o formato Original gerar um arquivo que o Audacity não consegue abrir, tente selecionar MP3 ou WAV na aplicação. Também é possível verificar se o FFmpeg está configurado nas preferências do Audacity.