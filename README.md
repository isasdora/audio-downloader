# Audio Downloader

Aplicativo desktop simples em Python para baixar a faixa de áudio de um vídeo, quando o download for permitido e você tiver os direitos ou autorização necessários.

A interface permite colar uma URL, escolher a pasta de destino e acompanhar o andamento do download.

## Recursos

* Interface gráfica simples com Tkinter.
* Seleção da pasta de destino.
* Download da melhor faixa de áudio disponível.
* Barra de progresso e mensagens de status.
* Não baixa playlists inteiras.

## Requisitos

* Python 3.10 ou superior.
* `pip`.
* Conexão com a internet.
* FFmpeg é opcional para o modo atual, pois o aplicativo salva a faixa no formato disponibilizado pela fonte. Ele será necessário caso você queira adicionar conversão para MP3 ou outros formatos.

## Como executar

### 1\. Baixe ou clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/audio-downloader.git
cd audio-downloader
```

### 2\. (Recomendado) Crie um ambiente virtual

No Windows:

```powershell
py -m venv .venv
.venv\\Scripts\\activate
```

No macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3\. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

### 4\. Execute

```bash
python app.py
```

## Como usar

1. Abra o aplicativo.
2. Cole a URL do vídeo.
3. Escolha a pasta onde deseja salvar o áudio.
4. Clique em **Baixar áudio**.
5. Aguarde a mensagem de conclusão.

O arquivo será salvo na pasta escolhida, usando o formato de áudio disponibilizado pela fonte.

## Tecnologias

* Python
* Tkinter
* yt-dlp

