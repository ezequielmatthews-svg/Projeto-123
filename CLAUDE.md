# Fita Maldita — regras dos roteiros

Canal de terror no TikTok (@fitamaldita1989). Séries: Prédio 42 e Censo 1991 (Os Valença encerrada).

## Três regras de vídeo curto (valem para todo roteiro)
1. **Frases faladas curtas:** no máximo ~10 palavras por frase. Fala longa vira duas ou três frases.
2. **Algo novo a cada 3–5 s:** um corte, um texto na tela ou uma virada na fala. Nunca mais de 5 s parado.
3. **Sem som também funciona:** o texto na tela (legendas em blocos de até 3 palavras, títulos, contadores, bilhetes, fichas) conta a história sozinho.

## Regras do canal
- Gancho com ação ou imagem forte no primeiro quadro; palavra de busca escrita na tela nos 3 primeiros segundos.
- Episódios das séries com 61–75 s (acima de 1 min); teasers de 12–15 s.
- Tensão em vez de susto; detalhe sensorial; final ambíguo; a última frase termina em vírgula ou dois-pontos.
- Lendas sempre com "a lenda diz" / "contam que"; sem gore; sem zombar de religião; entidades afro-brasileiras nunca como monstro; seres indígenas como guardiões.
- Prédio 42: quem é de fora diz "a gente"; só a Dona Célia vê o Mateus.
- Passar falas e legendas pela skill `humanizer` antes de gerar as vozes.
- Fluxo: roteiro → animação muda → aprovação → vozes (ElevenLabs, uma tentativa por fala, avisar o custo antes) → sons → MP4.
- Antes de entregar um MP4, rodar `python3 scripts/checar_mp4.py <mp4> --duracao N [--preto-ok a-b]` e só entregar se APROVADO.
- Efeitos de cena (entradas, legenda palavra a palavra, contador, soco de zoom, rota se desenhando): usar os nomes e parâmetros da skill `biblioteca-de-motion-documental`.
- Nunca postar pelo usuário; marcar "Conteúdo gerado por IA".
