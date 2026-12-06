# Fita Maldita — regras dos roteiros

Canal de terror no TikTok (@fitamaldita1989). Séries: Prédio 42 e Censo 1991 (Os Valença encerrada).

## Três regras de vídeo curto (valem para todo roteiro)
1. **Frases faladas curtas:** no máximo ~10 palavras por frase. Fala longa vira duas ou três frases.
2. **Algo novo a cada 3–5 s:** um corte, um texto na tela ou uma virada na fala. Nunca mais de 5 s parado.
3. **Sem som também funciona:** o texto na tela (legendas, títulos, contadores, bilhetes, fichas) conta a história sozinho.
   - Legendas em blocos curtos, de preferência com 3 palavras, mas sem forçar: o bloco pode ter 4 ou 5 palavras quando o corte separaria um nome, uma data ou uma expressão (nunca "MATO / GROSSO", "QUINTA PRA / SEXTA"). Vale o que soar mais natural, e não se muda a fala só pra caber em 3 palavras.
   - Cortar onde a fala respira: na pontuação ou antes de "que", "onde", "e", "mas". Nunca terminar o bloco em "de", "do", "o", "a", "e", "que", e evitar bloco de uma palavra solta (só quando a palavra pesa sozinha, como "PAROU.").

## Regras do canal
- Gancho com ação ou imagem forte no primeiro quadro; palavra de busca escrita na tela nos 3 primeiros segundos.
- Episódios das séries com mais de 1 min (61 s a ~2 min): a história não pode ser apressada, mas o gancho dos primeiros 3 s vale ainda mais em vídeo longo; teasers de 12–15 s.
- Tensão em vez de susto; detalhe sensorial. **Toda história tem final fechado:** o conflito se resolve e fica claro o que aconteceu (pode sobrar um último arrepio, mas nada de final em aberto ou frase cortada no fim).
- Lendas sempre com "a lenda diz" / "contam que"; sem gore; sem zombar de religião; entidades afro-brasileiras nunca como monstro; seres indígenas como guardiões.
- Prédio 42: quem é de fora diz "a gente"; só a Dona Célia vê o Mateus.
- Censo 1991 (ficha): todo campo e coluna da ficha vale para todos os moradores e aparece já na primeira vez que a ficha é mostrada. O detalhe estranho (a linha a mais) sempre usa um campo que já existe para todos, nunca um rótulo novo só para ele. O layout da ficha é o mesmo em todas as casas.
- Passar falas e legendas pela skill `humanizer` antes de gerar as vozes.
- Fluxo: roteiro → animação muda → aprovação → vozes (ElevenLabs, uma tentativa por fala, avisar o custo antes) → sons → MP4.
- Antes de entregar um MP4, rodar `python3 scripts/checar_mp4.py <mp4> --duracao N [--preto-ok a-b]` e só entregar se APROVADO.
- Efeitos de cena (entradas, legenda palavra a palavra, contador, soco de zoom, rota se desenhando): usar os nomes e parâmetros da skill `biblioteca-de-motion-documental`.
- Nunca postar pelo usuário; marcar "Conteúdo gerado por IA".
