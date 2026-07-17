# 🏆 FNAF Album - Coleção de Animatrônicos

O **FNAF Album - Coleção de Animatrônicos** é uma aplicação web interativa que simula um álbum físico de figurinhas colecionáveis. Este projeto é um tributo interativo ao universo de Five Nights at Freddy's, reunindo os animatrônicos mais assustadores e marcantes da franquia.

---

## 🎯 Objetivo do Projeto

O principal objetivo deste projeto é proporcionar uma experiência nostálgica e altamente interativa de colecionar figurinhas no ambiente digital. Ele serve como uma demonstração prática de:
1. **Manipulação dinâmica do DOM** e animações CSS avançadas.
2. **Sintetização de áudio em tempo real** usando a Web Audio API (geração de efeitos sonoros sem arquivos de áudio externos).
3. **Integração Frontend-Backend**, consumindo uma API REST para carregar e preencher dinamicamente as figurinhas adquiridas nos respectivos slots do álbum.

---

## 📁 Estrutura de Arquivos e Funcionalidades

O projeto é composto por três arquivos principais no frontend:

### 1. 📄 [index.html](file:///d:/Alura/Imers%C3%A3o%20Arquitetura%20Web%20com%20IA/i-arq-ia-alura-album-main/index.html)
Define a estrutura semântica e o conteúdo do álbum.
* **Capa e Contracapa:** Páginas com acabamento rígido e elementos estéticos premium, como colagens tridimensionais, efeitos holográficos (*shine*) e textos estilizados.
* **Páginas Temáticas:**
  * **Pág. 1 - Os Clássicos da Pizzaria (FNAF 1):** Os clássicos animatrônicos da primeira pizzaria (ex: Freddy Fazbear, Bonnie, Chica, Foxy, Golden Freddy).
  * **Pág. 2 - Os Modelos Toy e Novos Rostos (FNAF 2):** Versões aprimoradas e novos personagens (ex: Toy Freddy, Toy Bonnie, Toy Chica, Mangle, Puppet).
  * **Pág. 3 - Atrações de Terror e Pesadelos (FNAF 3 & 4):** Versões aterrorizantes e alucinações (ex: Springtrap, Phantom Freddy, Nightmare Fredbear, Nightmare, Plushtrap).
  * **Pág. 4 - Os Animatrônicos Funtime (Sister Location):** Máquinas avançadas de entretenimento subterrâneo (ex: Circus Baby, Funtime Freddy, Funtime Foxy, Ballora, Ennard).
  * **Pág. 5 - Pizzeria Simulator & Salvados (FNAF 6):** Animatrônicos recuperados e ajudantes de gerenciamento (ex: Helpy, Lefty, Scrap Baby, Scraptrap, Molten Freddy).
  * **Pág. 6 - Os Glamrocks do Mega Pizzaplex (Security Breach):** Os astros do Mega Pizzaplex sob as luzes neon (ex: Glamrock Freddy, Glamrock Chica, Montgomery Gator, Roxanne Wolf e um slot especial para você colocar seu animatrônico favorito).
* **Controles do Usuário:** Botões para navegação lateral (anterior/próximo), controle de som (mutar/desmutar) e alternador de esquema de cores (Trocar tema).
* **Dependências Externas:** Importação da biblioteca `St.PageFlip` via CDN para simular a física de virada de páginas de livros.

### 2. ⚡ [app.js](file:///d:/Alura/Imers%C3%A3o%20Arquitetura%20Web%20com%20IA/i-arq-ia-alura-album-main/app.js)
Responsável por toda a lógica de comportamento e interatividade da aplicação.
* **Física e Controle do Álbum:** Inicializa a biblioteca `PageFlip` configurando dimensões, sombras e transições snappier (800ms). Implementa um sistema personalizado para detectar gestos de clique e arraste (*drag-and-drop*) e suporte a setas do teclado (Esquerda/Direita).
* **Sintetizador de Efeitos Sonoros:** Utiliza a **Web Audio API** para gerar dinamicamente o som físico de folhas de papel virando. O efeito utiliza ruído branco (*white noise*) processado através de filtros dinâmicos de passa-banda (*bandpass filter*) e passa-baixa (*lowpass filter*) com uma rampa de frequência exponencial descendente (simulando a distância da folha ao se mover).
* **Consumo de API (Integração):** Tenta se conectar à API backend (rodando por padrão em `http://localhost:8000/figurinhas`). Ao obter sucesso, mapeia as figurinhas disponíveis e insere dinamicamente as imagens (`<img class="sticker-img">`) nos slots corretos, aplicando uma animação de "colagem" suave.

### 3. 🎨 [style.css](file:///d:/Alura/Imers%C3%A3o%20Arquitetura%20Web%20com%20IA/i-arq-ia-alura-album-main/style.css)
Responsável pela identidade visual futurista e premium do projeto.
* **Paleta de Cores:** Possui dois esquemas de cores dinâmicos. O tema clássico (padrão) traz cores inspiradas em tons profundos de vermelho escuro e preto (Classic Horror). O tema alternativo (Retro Neon) traz uma estética neon com tons de roxo retrô, rosa choque e ciano.
* **Efeitos Visuais Premium:**
  * **Efeito Glitch:** Aplicado ao título da capa para uma estética cyberpunk.
  * **Capa 3D Holográfica:** Esfera tecnológica centralizada com anéis que orbitam em eixos diferentes e sofrem pulsação de escala.
  * **Colagem de Mini Cards:** Mini-figurinhas flutuantes com animações de levitação independentes na capa.
  * **Física do Livro:** Sombras dinâmicas e gradientes lineares nas bordas internas das páginas (lombada) para dar profundidade e sensação tridimensional.
  * **Slots e Colagem:** Efeito de bordas tracejadas para slots vazios e animação de escala e opacidade (*sticker-aparecer*) ao colar uma figurinha.

---

## 🛠️ Tecnologias Utilizadas

* **HTML5:** Estruturação semântica da aplicação.
* **CSS3 (Vanilla):** Estilização, animações, variáveis nativas e layouts dinâmicos (Grid/Flexbox).
* **JavaScript (ES6+):** Lógica da aplicação, navegação por gestos e integração assíncrona.
* **Web Audio API:** Geração dinâmica de efeitos sonoros matematicamente sintetizados.
* **PageFlip Library:** Biblioteca especializada em simulação física de folheamento de páginas.

---

## 🚀 Como Executar o Projeto

1. Certifique-se de que os arquivos do frontend (`index.html`, `style.css` e `app.js`) estejam no mesmo diretório.
2. Para ver as figurinhas coladas no álbum, é necessário iniciar o servidor backend correspondente (ex: executando a API FastAPI na porta `8000`).
   ```bash
   # Exemplo de comando para iniciar o backend (dentro da pasta do backend)
   uvicorn main:app --reload
   ```
3. Abra o arquivo `index.html` em seu navegador utilizando um servidor local (como a extensão Live Server do VS Code) para evitar problemas de CORS com requisições locais.
