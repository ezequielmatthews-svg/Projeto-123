# Ideia guardada: vídeo realista (estilo "frutas humanoides") com placa alugada

Status: **em espera** (decisão do canal: seguir com o motor próprio por enquanto).

## Por que
- O visual ultrarrealista viral vem de modelos de vídeo por IA (Veo, Kling, Seedance, e os abertos Wan 2.2, LTX-Video, HunyuanVideo).
- O servidor da sessão não tem GPU (4 CPUs, 15 GB RAM): não roda esses modelos.
- O notebook do usuário (Windows) ainda não foi verificado (Gerenciador de Tarefas → Desempenho → GPU).

## Custos de referência (estimativas do ElevenLabs, nov/2026, 1 clipe curto)
| Modelo | Créditos |
|---|---|
| LTX v2 Fast | ~1.450 |
| Kling 2.5 Turbo | ~2.100 |
| Veo 3.1 Lite | ~2.400 |
| Seedance 2 Mini | ~4.600 |
| Kling 3 Pro | ~5.100 |
| Veo 3.1 Fast | ~7.300 |
| Seedance 2.5 | ~14.000 |
Episódio de 70 s = 10–15 clipes. Híbrido (só 3 momentos fortes): ~6.500–7.500 créditos.

## Plano com placa alugada (RunPod ou similar; confirmar preços antes)
1. Roteiros da semana aprovados de uma vez.
2. Narração primeiro (define a duração de cada clipe). Manter ElevenLabs no começo; testar voz aberta (XTTS/F5-TTS) depois. Não clonar vozes de terceiros.
3. Imagens de referência dos personagens (consistência entre clipes).
4. Uma sessão de 3–6 h de GPU com todos os clipes da semana (ComfyUI + Wan 2.2 / LTX), com lip-sync aberto se precisar.
5. Montagem no nosso motor: narração, sons, legendas, OSD "REC", ficha, mapa, teasers.

## Para ativar
- Usuário cria conta no provedor e coloca ~US$ 10.
- Chave de API pelo formulário seguro (request_credential); liberar o host do provedor na rede do ambiente.
- Teste: 1 clipe do gancho do Corpo Seco + 1 teste de voz aberta.
