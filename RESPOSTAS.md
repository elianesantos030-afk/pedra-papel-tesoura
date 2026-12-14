# Respostas do projeto

1. O aplicativo é dividido em tela de jogo e tela de histórico.
2. O cliente envia somente a jogada.
3. A API é responsável pelo sorteio do servidor, cálculo do resultado e persistência.
4. O banco SQLite preserva as rodadas.
5. O placar é calculado contando vitória, derrota e empate no histórico.
6. Campos extras como resultado ou jogada_servidor são rejeitados com 422.
7. O cliente usa timeout de 15 segundos, bloqueia o botão durante o envio e não inventa resultado em caso de falha.
