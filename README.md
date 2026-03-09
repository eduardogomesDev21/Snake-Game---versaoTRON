Welcome the Gride! 🕹️⚡

Bem-vindo ao TRON: Snake, um jogo da cobrinha inspirado no filme TRON: O Legado!
Controle a sua moto de luz pelas grades neon e colete os Discos de Identidade sem bater nas paredes ou na sua própria cauda.

Este projeto é dividido em Front-end e Back-end, funcionando juntos para registrar a pontuação máxima.
<img width="1334" height="610" alt="image" src="https://github.com/user-attachments/assets/a3f32c55-593a-477e-a1e2-79a4550fc056" />


🖥️ Front-end (Front.html)

O front é feito em HTML, CSS e JavaScript puro, com estilo neon inspirado no universo TRON:

Canvas preto com linhas brancas simulando a grade.

Moto laranja como a cabeça da cobra e cauda de luz laranja neon.

Discos cianos para coletar e aumentar a cauda.

Pontuação atual e máxima exibidas na tela.

O front se comunica com o backend via fetch para enviar a pontuação ao final de cada jogo e receber a pontuação máxima atualizada.

Como abrir:

Abra Front.html diretamente no navegador ou via Live Server.

A tela vai mostrar o jogo e o High Score puxado do backend.

🐍 Back-end (Back.py)

O backend é feito em Python com Flask e é responsável por:

Receber a pontuação final do front (POST /score).

Retornar a pontuação máxima (GET /score).

Servir como API simples para manter o High Score entre partidas.

Como rodar:

Instale dependências:

pip install flask flask-cors

Execute o backend:

python Back.py

O backend vai rodar na porta configurada (padrão: 8000):

http://127.0.0.1:8000
🔗 Comunicação Front ↔ Back

O front envia a pontuação final para o backend usando:

fetch("http://127.0.0.1:8000/score", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ score: score })
})

E pega a pontuação máxima para mostrar na tela:

fetch("http://127.0.0.1:8000/score")
.then(res => res.json())
.then(data => updateHighScoreDisplay(data.high_score));
🎨 Estilo Tron

Fundo preto com linhas brancas (grade).

Cabeça da cobra: moto laranja com brilho neon.

Cauda da cobra: rastro de luz laranja neon.

Comida: discos de identidade em ciano neon.

Texto e pontuação: ciano e laranja neon com sombras.

⚡ Instruções de Jogo

Controle a moto com Setas do Teclado ou W A S D.

Colete discos para crescer a cauda.

Não bata nas paredes nem na própria cauda!

Pressione ESPAÇO para reiniciar após o fim de jogo.
