from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import glob

# Criando a instância da aplicação FastAPI. Essa instância será usada para
# definir as rotas (endpoints) e gerenciar a aplicação.
app = FastAPI()

# Configurando o middleware CORS para aceitar requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- CORREÇÃO: Definição das variáveis PASTA_BASE e PASTA_IMAGENS ---
# Obtém o caminho absoluto do diretório onde o arquivo main.py está localizado
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
# Constrói o caminho absoluto para a pasta de imagens
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# Lista de figurinhas de exemplo (simulando uma base de dados)
# figurinhas = [
#     {"id": 1, "nome": "Alan Turing", "categoria": "IA", "imagem_url": "/imgs/01-alan-turing.jpg"},
#     {"id": 2, "nome": "John McCarthy", "categoria": "IA", "imagem_url": "/imgs/02-john-mccarthy.jpg"}
# ]
figurinhas = [
  {
    "id": 1,
    "nome": "Freddy Fazbear",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/01-freddy-fazbear.jpg"
  },
  {
    "id": 2,
    "nome": "Bonnie",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/02-bonnie.jpg"
  },
  {
    "id": 3,
    "nome": "Chica",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/03-chica.jpg"
  },
  {
    "id": 4,
    "nome": "Foxy",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/04-foxy.jpg"
  },
  {
    "id": 5,
    "nome": "Golden Freddy",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/05-golden-freddy.jpg"
  },
  {
    "id": 6,
    "nome": "Toy Freddy",
    "categoria": "FNAF 2",
    "imagem_url": "/imgs/06-toy-freddy.jpg"
  },
  {
    "id": 7,
    "nome": "Toy Bonnie",
    "categoria": "FNAF 2",
    "imagem_url": "/imgs/07-toy-bonnie.jpg"
  },
  {
    "id": 8,
    "nome": "Toy Chica",
    "categoria": "FNAF 2",
    "imagem_url": "/imgs/08-toy-chica.jpg"
  },
  {
    "id": 9,
    "nome": "Mangle",
    "categoria": "FNAF 2",
    "imagem_url": "/imgs/09-mangle.jpg"
  },
  {
    "id": 10,
    "nome": "Puppet",
    "categoria": "FNAF 2",
    "imagem_url": "/imgs/10-puppet.jpg"
  },
  {
    "id": 11,
    "nome": "Springtrap",
    "categoria": "FNAF 3 & 4",
    "imagem_url": "/imgs/11-springtrap.jpg"
  },
  {
    "id": 12,
    "nome": "Phantom Freddy",
    "categoria": "FNAF 3 & 4",
    "imagem_url": "/imgs/12-phantom-freddy.jpg"
  },
  {
    "id": 13,
    "nome": "Nightmare Fredbear",
    "categoria": "FNAF 3 & 4",
    "imagem_url": "/imgs/13-nightmare-fredbear.jpg"
  },
  {
    "id": 14,
    "nome": "Nightmare",
    "categoria": "FNAF 3 & 4",
    "imagem_url": "/imgs/14-nightmare.jpg"
  },
  {
    "id": 15,
    "nome": "Plushtrap",
    "categoria": "FNAF 3 & 4",
    "imagem_url": "/imgs/15-plushtrap.jpg"
  },
  {
    "id": 16,
    "nome": "Circus Baby",
    "categoria": "SISTER LOCATION",
    "imagem_url": "/imgs/16-circus-baby.jpg"
  },
  {
    "id": 17,
    "nome": "Funtime Freddy",
    "categoria": "SISTER LOCATION",
    "imagem_url": "/imgs/17-funtime-freddy.jpg"
  },
  {
    "id": 18,
    "nome": "Funtime Foxy",
    "categoria": "SISTER LOCATION",
    "imagem_url": "/imgs/18-funtime-foxy.jpg"
  },
  {
    "id": 19,
    "nome": "Ballora",
    "categoria": "SISTER LOCATION",
    "imagem_url": "/imgs/19-ballora.jpg"
  },
  {
    "id": 20,
    "nome": "Ennard",
    "categoria": "SISTER LOCATION",
    "imagem_url": "/imgs/20-ennard.jpg"
  },
  {
    "id": 21,
    "nome": "Helpy",
    "categoria": "FNAF 6",
    "imagem_url": "/imgs/21-helpy.jpg"
  },
  {
    "id": 22,
    "nome": "Lefty",
    "categoria": "FNAF 6",
    "imagem_url": "/imgs/22-lefty.jpg"
  },
  {
    "id": 23,
    "nome": "Scrap Baby",
    "categoria": "FNAF 6",
    "imagem_url": "/imgs/23-scrap-baby.jpg"
  },
  {
    "id": 24,
    "nome": "Scraptrap",
    "categoria": "FNAF 6",
    "imagem_url": "/imgs/24-scraptrap.jpg"
  },
  {
    "id": 25,
    "nome": "Molten Freddy",
    "categoria": "FNAF 6",
    "imagem_url": "/imgs/25-molten-freddy.jpg"
  },
  {
    "id": 26,
    "nome": "Glamrock Freddy",
    "categoria": "SECURITY BREACH",
    "imagem_url": "/imgs/26-glamrock-freddy.jpg"
  },
  {
    "id": 27,
    "nome": "Glamrock Chica",
    "categoria": "SECURITY BREACH",
    "imagem_url": "/imgs/27-glamrock-chica.jpg"
  },
  {
    "id": 28,
    "nome": "Montgomery Gator",
    "categoria": "SECURITY BREACH",
    "imagem_url": "/imgs/28-montgomery-gator.jpg"
  },
  {
    "id": 29,
    "nome": "Roxanne Wolf",
    "categoria": "SECURITY BREACH",
    "imagem_url": "/imgs/29-roxanne-wolf.jpg"
  },
  {
    "id": 30,
    "nome": "Você",
    "categoria": "SECURITY BREACH",
    "imagem_url": "/imgs/30-angelo-nunes-camargo.png"
  }
]

figurinhas_coladas = [
    {
    "id": 1,
    "nome": "Freddy Fazbear",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/01-freddy-fazbear.jpg"
  },
  {
    "id": 2,
    "nome": "Bonnie",
    "categoria": "FNAF 1",
    "imagem_url": "/imgs/02-bonnie.jpg"
  }
]

# Montando os arquivos estáticos (a pasta 'imgs')
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Definindo um endpoint do tipo GET na rota raiz ("/").
# A decoração '@app.get("/")' indica que a função abaixo será executada
# sempre que houver uma requisição HTTP GET para o caminho raiz.
@app.get("/")
def hello_world():
    # Retorna um dicionário que o FastAPI converterá automaticamente em JSON.
    return {"mensagem": "Olá, mundo! 🌍"}

# Definindo um endpoint do tipo GET na rota "/figurinhas".
# A decoração '@app.get("/figurinhas")' indica que a função abaixo será executada
# sempre que houver uma requisição HTTP GET para o caminho '/figurinhas'.
@app.get("/figurinhas")
def listar_figurinhas():
    # Retorna a lista contendo as figurinhas de exemplo definidas globalmente.
    return figurinhas

@app.get("/figurinhas/total")
def estatisticas_album():
    return{
        "total_album": len(figurinhas),
        "coladas": len(figurinhas_coladas),
        "faltam": len(figurinhas) - len(figurinhas_coladas)
    }
    
# Endpoint que retorna a imagem de uma figurinha pelo seu ID.
# Usa glob para localizar o arquivo com o prefixo correspondente na pasta figurinhas/.
@app.get("/figurinhas/{id}/imagem")
def obter_imagem_figurinha(id: int):
    padrao = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")
    arquivos = glob.glob(padrao)
    if not arquivos:
        raise HTTPException(status_code=404, detail="Imagem não encontrada")
    return FileResponse(arquivos[0])

# Definindo um endpoint do tipo GET na rota "/figurinhas/{id}".
# O '{id}' na rota é um parâmetro dinâmico. O FastAPI garante que ele seja passado
# para a função como o tipo especificado (neste caso, int).
@app.get("/figurinhas/{id}")
def obter_figurinha(id: int):
    # Percorre a lista de figurinhas em busca do ID correspondente
    for figurinha in figurinhas:
        if figurinha["id"] == id:
            return figurinha
    # Se a figurinha não for encontrada após percorrer a lista,
    # lança uma exceção HTTP com status 404 (Not Found).
    raise HTTPException(status_code=404, detail="Figurinha não encontrada")

