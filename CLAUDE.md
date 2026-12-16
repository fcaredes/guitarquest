# Trilha da Guitarra — instruções para o Claude Code

App de estudo de guitarra no estilo Duolingo, feito para um menino de 13 anos com dificuldade de concentração e pouca motivação. Os pais aprovam a passagem de nível com uma senha. Tudo em português do Brasil.

Leia também: `docs/curriculo.md` (o que ensinar e em que ordem), `docs/ux.md` (regras de experiência), `docs/banco-de-dados.md` (sincronização opcional) e `docs/design.md` (estilo de ilustração e cadeia de revisão de design).

## Regras que não mudam

- **Sem etapa de build.** O app inteiro é o `index.html` (HTML + CSS + JS), mais `sw.js`, `manifest.webmanifest` e `icons/`. Ele abre direto no navegador e é publicado como site estático (GitHub Pages).
- **Tema claro fixo.** Cor principal laranja `#ea580c` (`--pri`), dourado `#ffc928` para "agora" e "concluído", vermelho `--bad` só para erro.
- **Uma ação principal por tela**, sempre embaixo, ao alcance do polegar. Durante a execução, nada exige toque: o app conta, acende e avança sozinho.
- **Letra grande para o que se lê de longe** (nota, acorde, contagem). O celular fica apoiado a cerca de 1 m.
- **Nunca tirar XP nem punir erro.** O "De novo" é sempre livre.
- **Não quebrar o progresso salvo.** A chave do `localStorage` é `trilha-guitarra-v1`. Campo novo entra em `blank()`. Se mudar o formato de um campo, escreva uma migração no carregamento.
- **Sem letras de música nem conteúdo protegido** dentro do app. Riffs e bases são originais.
- **Toda mudança no app → aumente `VERSION` no `sw.js`**, senão o celular continua com a versão antiga em cache.

## Como o código está organizado (index.html)

| Bloco | O que faz |
| --- | --- |
| `FORMS`, `CH`, `BAR`, `FIELDS`, `BLOCKS` | Dados musicais: formas de escala e arpejo (casas por corda, da corda 6 à 1; `arp`, `ord`, `noimp`, `fam`, `lead`, `_fg`), acordes (`x32010`; `BAR` = desenha pestana), campos harmônicos e os 8 níveis atuais (`xc` = grupo de troca de corda, `guide` = improviso guiado) |
| `XC` | Troca de corda (palhetada nas cordas soltas), grupos A–D tirados do mini-curso; viram `TECHS` escondidas (`hide`) |
| `GUIDE`, `gAt`, `gStep`, `genPhrase` | Improviso guiado (Collura): ritmo fixo, tema e variação, pergunta e resposta, nota-alvo. Passo `imp` com `g`, `bars`, `cell`, `demo`, `all` |
| `TOMS`, `FM()`, `SY()`, `K()` | Tons. Use sempre `FM(id)` e `SY(id)` (nunca `FORMS[...]`/`STY[...]`): aceitam `id@tom` (ex.: `p1@11` = forma 1 em Si menor, `rock@11` = base em Si menor), movendo casas, acordes e nomes. No Praticar: Escala (tipo, `STYPE`) → Forma (`FL`) → Tom; o tom vale por tipo (`UI.tM` maior, `UI.tm` menor; null = original) e `K()` aplica. Acordes: Original/Maior/Menor + nota (`UI.cmode`, `UI.cM`, `UI.cm`, `KPq`), só as sequências daquele tipo; vários desenhos por acorde (`chordAlts`: o de `CH` e os móveis de `CHQ`, com `r` = corda da tônica e `o` = deslocamento; botão "Outro desenho" guarda a escolha em `S.chv`); `chordShape` devolve o escolhido. Tons com bemol/sustenido: `KMAJ`/`KMIN`. Tríades: `SUBF` cria as posições `tC1..3`/`tAm1..3`. Do nível 5 em diante: seletor de tom no Praticar, lição "Ache o tom" (`a:`) e tom do dia no Treino. **Escala ou arpejo novo (menor harmônica, modos, menor melódica…) entra em `STYPE` com `q` ("M"/"m") e os nomes das formas em `FL`**, para seguir o mesmo Tipo → Forma → Tom; os tons aparecem como "C (Dó maior)" (`keyName`) |
| `METERS` | Compassos (4/4, 3/4, 2/4, 6/8, 5/4, 7/8), liberados por nível (`lvl`) no metrônomo e nas bases |
| `S`, `blank()`, `save()` | Estado do aluno e gravação no `localStorage` (+ sincronização com o banco do Claude quando roda como artifact; fora dele é ignorada) |
| `FB`, `fbGet`, `grp*`, `vDisputa`, `vJoin` | **Disputa** (ranking entre amigos, Firebase `trilha-guitarra`, carregado só quando há disputa). `S.grp` = `{id, own}`; convite = link `?d=CÓDIGO` (tela `vJoin` com instalar + nome) ou botão "Tenho um código". A senha do coordenador vai para os convidados só embaralhada (`S.pinH`, conferida por `pinCheck`). Placar em `g/{código}/m/{uid}` (campo `inst`: `'guitarra'` aqui, `'bateria'` no app irmão Trilha da Bateria, mesmo Firebase e mesmo grupo; `DRUMURL`, `drumLine`; etiqueta `.inst` no ranking; `grpPush` grava sem `inst` se a regra antiga recusar); regras em `docs/firestore.rules` (publicar pelo console do Firebase ao mudar). O service worker nunca põe o Firebase no cache |
| `M`, `bus` | Metrônomo com Web Audio: `M.start({bpm, sub, cb, tone, band})`, lookahead scheduler. Todo som de música (clique, base, notas, técnicas) sai por `bus(c)` (compressor + ganho + limitador); clique = bipe quadrado filtrado 1650/2000/2500 Hz |
| `Bd`, `STY`, `bandFor`, `gnote`, `strum`, `voice` | Base de improviso gerada: bateria, baixo e guitarra com corda sintetizada (Karplus-Strong, `ksBuf`; `dist:1` passa pelo amplificador `Bd.dist`). Cada estilo tem levada própria em `bandFor` (power chord abafado no rock/metal, boogie no blues/rock'n'roll, batida no pop, acordes soando na balada, contratempo no funk, bum-tchá no country). Sem melodia por cima. `ytURL` = busca de bases parecidas no YouTube (Praticar › Improviso) |
| `TU`, `yin()`, `micStart()` | Afinador: detecção de altura por YIN no microfone. **Reaproveite o `yin()` para escutar as lições.** |
| `TECHS` + motor de técnicas | Biblioteca de técnicas animadas (ver abaixo) |
| `P`, `setupPlayer`, `playerStep` | Player das lições de escala (nota acesa no tempo) e de acordes (troca guiada) |
| `buildLesson`, `setStep`, `passStep`, `vLesson`, `renderAct` | Motor de lições: passos `see`/`play`/`learn`/`quiz`/`tdemo`/`tplay`, fases `ready`/`run`/`seen`/`judge` |
| `pracGroups`, `accHTML` | Praticar: Escalas, Acordes, Improviso e Técnicas abrem grupos que abrem e fecham (`UI.pcat`, `UI.pgrp`, ações `pcat`/`pgrp`/`pitem`); o item abre a tela cheia, e `pexit` volta ao grupo |
| `actx`, `sfx`, `fbHead`, `PRAISE`, `ansSfx` | Sons sintetizados iguais aos do app da bateria (`tap`, `open`, `ok`, `combo`, `no`; `TAPS` no despachante de cliques) e barra de resposta estilo Duolingo no quiz, ouvido, símbolos e "Ache a casa" (seguidas em `L.cb`/`Q.cb`) |
| `scrollCur`, `UI.lastNode` | Ao voltar de uma lição, a trilha centraliza a bolinha aberta no espaço livre e pisca um anel dourado (`.node.back`) |
| `vHome`, `vPrac`, `vTechs`, `vTuner`, `vProva`, `vPais` | Telas |
| `A` | Todas as ações de clique (`data-act` + `data-arg`) |

### Como descrever uma técnica (`TECHS`)

Cada técnica é uma sequência de notas com `4 × sub` passos (4 tempos por volta):

```js
alt:{name:'Palhetada alternada', short:'Alternada', grp:0, lvl:1, win:[4,8], sub:2,
  n:[NN(6,5,'d',0,{fg:1}), NN(6,8,'u',0,{fg:4}), ...],
  cap:'dica fixa', lead:'frase da lição', chal:'frase do desafio', bpm:[60,80]}
```

- `NN(corda, casa, palheta, tipo, extras)` — corda 1 = Mi agudo. Palheta: `d` baixo, `u` cima, `m`/`a` dedos, `T` tapping.
- Tipos que **começam** um som: `p` (padrão), `h`, `po`, `L`, `tap`, `x` (abafada), `pm`, `nh` (harmônico), `ph` (pinch), `sw` (volume swell), `pb` (pré-bend, com `b`).
- Tipos que **continuam** o som anterior: `hold`, `bd` (bend, `b` em semitons), `vb`, `rl`, `dv`/`up` (alavanca), `sl` (slide, com `from`).
- Extras: `fg` dedo, `s2`/`f2` segunda nota (double stop), `help` dedos fixos de um acorde, `keep` mostra a mão anterior (two-hand).
- O desenho, a tablatura, a legenda e o som saem sozinhos dessa descrição.

## Próximos passos, em ordem

1. **Publicar como app instalável** no GitHub Pages (repositório público, pasta raiz, arquivo `.nojekyll` já incluído). Conferir que instala no Android (Chrome) e no iPhone (Safari → Adicionar à Tela de Início) e que abre sem internet.
2. **Escutar a guitarra nas lições de escala** (o maior ganho). Botão "Ouvir minha guitarra" na lição. A cada passo do player, comparar a nota detectada pelo `yin()` com a nota esperada (mesma nota, ±50 cents, dentro de uma janela em volta da batida). A bolinha da vez fica verde ao acertar. No fim, mostrar "% de notas certas" e passar sozinho se ≥ 90%. Manter o "Saiu limpo?" como alternativa quando não houver microfone.
3. **Escutar acordes** nas trocas (cromagrama simples: energia por classe de nota e comparação com as notas do acorde).
4. **Aquecimento** (saúde): já entra no Treino do dia. O pai decidiu em 2026-12-10: **sem aviso de pausa**.
5. **Níveis 9 a 20** seguindo `docs/plano-niveis-9-20.md` (plano com fontes e decisões do pai), em 4 blocos: 9–10 ✅, 11–13 ✅, 14–16 ✅, 17–20 ✅ (2026-12-10). A trilha termina no nível 20 com o troféu "Fim da trilha" (`ROAD` vazio). Feito no bloco 1:
   - lição de **ritmo** (`RIT`, nó `r:`, `S.rit`): player `kind:'rit'`, 16 casinhas por compasso (`C` acorde, `M` abafado, `A` acento, `N` nota, `-` continua, `.` silêncio), som em `ritBand`, "Ver e ouvir" no próprio passo (`ritdemo`, `L.rdemo`);
   - lição de **leitura** (`LER`, nó `l:`, `S.ler`): passo `info` com as figuras (`FIGS`) e partitura por tempo (`beatSVG`, figuras `q`, `ee`, `ssss`, `r`);
   - tétrades em `CH`/`CHQ` (`7M`, `m7(b5)`, `m6`); arpejos com sétima `a7M`, `am7`, `a7`, `am7b5` (`cq` = tipo do acorde, `kr` = tônica do tom; o nome segue o tom em `FM`); escala 3 por corda `q1..q7` (`q3`, desafio com 4 notas por clique).
   Blocos 2 e 3 (níveis 11–16):
   - lição de **ouvido** (`EAR`, nó `o:`, `S.ouv`): passos `earx` (exemplos), `ear` (pergunta; depois de responder, tocar na opção toca o exemplo) e `eco` (o app toca 3 notas da penta forma 1, ele repete e confere). `int`, `modo`, `fora`, `eco`;
   - passo `mc` (múltipla escolha com símbolo grande, usado em `LER['2']`, símbolos da tablatura);
   - menor harmônica `h1..h5`, frígio dominante `fd`, arpejo diminuto `ad7` (`km` = tom menor), menor melódica `me1..me5`, modos `dr1/dr2/mx1/mx2/fr1/ld1/lc1` (`md` = nome do modo, `mk` = número; tocam com drone grave da tônica em `playerStart`). `nwl` = legenda da nota azul clara. Nota fora da janela de 4 casas ganha anel tracejado (`stretchW`);
   - bases modais `dor/mix/fri/lid` com `fixed:1` (sem seletor de tom), `lvl` e `c` (nome curto do chip);
   - técnicas `lg3`, `th` (harmônico tocado), `ah` (harmônico artificial), `scr` (pick scrape), `bnp`, `sw5`, `lgs`. Tablatura com mais de 12 colunas quebra em 2 blocos;
   Bloco 4 (níveis 17–20):
   - técnicas `tps` (tapping na pentatônica) e `cme` (chord melody); ritmo `RIT.baixo` (baixo e acorde: `N` vira seta azul quando há acorde);
   - escalas simétricas `dd1`/`dm1`/`wt1` (dedos fixos em `_fg`, dedo esticado em `_st`), arpejo `a9`; acordes C7M(9), C9, E7(#9), G7(13);
   - ouvido `prog` (sequências) e `clima` (escala por clima); passos de ouvido aceitam `s.e` (revisão mistura vários);
   - **Monte sua sequência** (nó `c:`, passo `mont`, `CAMPO`, `S.comp`; as sequências dele entram no Praticar como "★ Minha");
   - **Show final** (nível 20, `rev`): nós `w:esc|aco|tec|imp|ouv` sorteados por `buildRev`, marcados em `S.gi['w'+id]`.
   - **trilha dobrada**: níveis passados e futuros aparecem como um cartão fechado (`ufold`, ação `lvo`, `UI.lvo`); só o nível atual fica aberto.
6. ✅ **Disputa com Firebase** (feita em 2026-12-10, ver a linha `FB` acima e `docs/banco-de-dados.md`). Prova aprovada de longe (2026-12-10): o aluno pede (`S.req`, vai no placar), o coordenador toca "Aprovar prova" no ranking (`grpApprove` grava `g/{código}/ap/{uid}`) e o celular do aluno abre o nível sozinho (`grpCheckAp` → `passLevel`).

### Fila pedida em 2026-12-09 (ainda não feita)

O pai pediu as regras de dedos e de sequências **tiradas de métodos, apostilas e apps, com a fonte, e não inventadas**. Ele quer ver a proposta e decidir antes de qualquer implementação.

- ✅ **Nome do exercício na contagem regressiva** (feito em 2026-12-10, função `ciShow`).
- ✅ **Dedos e sequências** (2026-12-10). O pai decidiu: sem mão direita (só palheta); botão Notas/Dedos e desenho da mão; sequências reta, grupos de 3, grupos de 4 e terças. Regras e fontes em `docs/proposta-dedos-e-sequencias.md`. Na lição, o passo de sequência depende do nível: 2 → grupos de 3, 3 → grupos de 4, 4 → terças.
- **Dedos na escala e nas técnicas.** Pesquisar como métodos, apostilas e apps indicam a mão esquerda (números 1–4, indicador/médio/anelar/mínimo, polegar) e a direita (p-i-m-a). Trazer a regra com fonte para o pai aprovar. Depois: mostrar os dedos nas bolinhas e ter um desenho de ajuda da mão em algum lugar.
- **Sequências para subir e descer escalas.** Pesquisar em materiais as sequências usadas para treinar e improvisar. A que o pai lembra é a de grupos de 3: desce 3 notas, recomeça da 2ª nota, desce mais 3, até o fim do desenho, e sobe do mesmo jeito. Levantar as outras (grupos de 4, terças etc.) com fonte, para ele escolher quais entram.

Feito em 2026-12-16 (v29): Treino do dia virou trilha de dias (`treinoNodes`: "Treino · dia N" depois do quiz, um por dia, os futuros apagados com `wait`; chaves `d` hoje, `dd:i` feitos, `dw:i` futuros, `dl` antes das lições; só o próximo treino aparece (o de amanhã só depois de fazer o de hoje, v31), o resto vira "+N treinos até a prova" (`num`), e a prova fica `vw` apagada enquanto houver treino por vir); player de escala acende só a nota da vez (sem a "próxima"); "Repetir ↻" no "Saiu limpo?" roda sem parar até Parar (`L.loop`); som novo (ver `M`/`Bd`). Também em 2026-12-16 (v30), aprovado pelo pai: **acordes pequenos** (`CHP`, nome `p:Am` mostra "Am"; lição `k:` com `B.small`, `S.gi.small`), ritmos **reggae** e **ijexá** no nível 8 (`B.rit` pode ser lista), funk do nível 10 com o E9 pequeno, bases `reggae`/`ijexa` (`w:1`, grupo "Reggae e ijexá"; `sub:4` = 16 casas por compasso), piano elétrico (`Bd.ep`) e órgão (`Bd.org`) nas bases, variação de força/tempo (humanizar), e dica de harmonia no improviso (`hTip`: grau, repouso, tensão, passagem). Fontes em `docs/proposta-ritmos-e-acordes-pequenos.md`.

Feito em 2026-12-10: Treino do dia na trilha (sessão guiada diária com aquecimento, escala com sequência, acordes, técnica e improviso), Praticar reformado (cards → tela cheia, opções num painel de baixo), afinador com cabeça de guitarra 6 em linha e afinações alternativas. Também feito: animação ao voltar da lição para a trilha, desenhos novos da mão e da cabeça da guitarra, nomes das cordas (e B G D A E) no braço. Aba "Eu" (perfil com título de guitarrista, estatísticas, semana, próximo prêmio, conquistas com 3 estrelas, técnicas; a área dos pais virou botão no fim) feita em 2026-12-10. Também em 2026-12-10: aquecimento cromático 1-2-3-4 (`cro`), 9 bases com escala sugerida, padrões vai-e-volta e zigue-zague, compassos no metrônomo e nas bases, e os níveis 5 a 8 (power chord e pestana, tríades e sus, blues, menor natural) com troca de corda e improviso guiado. Para os testes, `index.html?test` expõe `window.T.S`, `window.T.UI` e `window.T.A` (ações). Em 2026-12-10 (v22): "Ver e ouvir" volta depois de Parar (`demoBefore`, ação `rewatch`); botão voltar do celular volta uma tela (`histSync`/`goBack`); lição guarda de onde veio (`from`: prova, techs, prac); dedos das tríades (`pos:1`).

## Testes

```bash
pip install playwright numpy && python -m playwright install chromium
python tests/smoke_test.py            # abre o app, percorre trilha, lição, técnicas e afinador; falha se houver erro de JS
python tests/make_test_audio.py       # gera tests/a_string.wav (corda Lá desafinada e depois afinada)
python tests/smoke_test.py --mic      # testa o afinador com o microfone falso do Chromium
```

Antes de dizer que algo está pronto: rodar os testes, tirar screenshot em 390×844 (tamanho de celular) e olhar.

**Toda entrega visual passa pela cadeia de design** de `docs/design.md`: screenshots de cada estado → lista de verificação → agente `design-reviewer` → corrigir o que for "bloqueia"/"importante" → só então publicar. O nível de referência é o mascote; desenho amador não vai para o celular do aluno.
