# Proposta: dedos e sequências de escala

Tudo aqui vem das fontes citadas. Onde a ideia é minha e não da fonte, está escrito **sugestão**. **Decisão do pai (2026-12-10):** mão direita fica só com a palheta (sem p-i-m-a). Entram o botão Notas/Dedos, o desenho da mão e as quatro sequências (reta, grupos de 3, grupos de 4, terças). Implementado; a regra de dedos usada está no comentário de `fingersOf` no `index.html`.

## 1. Como indicar os dedos

### O que as fontes dizem

| Mão | Convenção | Fontes |
| --- | --- | --- |
| Esquerda (no braço) | **1** indicador, **2** médio, **3** anelar, **4** mínimo. O polegar, quando aparece, é **T** (raro, às vezes para baixo na corda 6). | [Dummies](https://www.dummies.com/article/academics-the-arts/music/instruments/guitar/guitar-specific-notation-fingering-indications-for-the-right-and-left-hands-149160/), [Wikipedia: Finger numbering](https://en.wikipedia.org/wiki/Finger_numbering), [Pickup Music](https://help.pickupmusic.com/en/articles/3837004-finger-numbering), [Berklee](https://online.berklee.edu/takenote/guitar-notation-basics/) |
| Direita (dedilhado) | **p** polegar, **i** indicador, **m** médio, **a** anelar, nomes vindos do espanhol. O mínimo não tem letra padrão (c, x, e ou q). | [Fender: PIMA](https://fender.com/articles/play/what-is-pima), [Dummies](https://www.dummies.com/article/academics-the-arts/music/instruments/guitar/guitar-specific-notation-fingering-indications-for-the-right-and-left-hands-149160/) |
| Palheta | ⊓ para baixo, V para cima. Já está no app. | (padrão de partitura e tablatura) |

Em português, a mesma numeração aparece em material de violão: o indicador é o dedo 1 e o médio é o 2, e quem é canhoto mantém a numeração ([Cursa](https://cursa.app/pt/pagina/lendo-diagramas-de-acordes-no-violao-e-montando-os-primeiros-acordes-mi-menor-e-la-menor)).

O app já segue isso: nas técnicas, o número dentro da bolinha é o dedo da mão esquerda, e `m`/`a` em azul são dedos da direita.

### Qual dedo em cada nota das pentatônicas

- **Padrão: um dedo por casa.** Numa janela de 4 casas, cada casa tem o seu dedo ([Guitar Tricks, fórum](https://www.guitartricks.com/forum/t/58172), [FaChords](https://www.fachords.com/guitar-scale-fingering/)).
- **Exceção comum:** quando duas notas na mesma corda estão a 3 casas de distância, usa-se 1–4 mais embaixo no braço e **1–3 mais em cima**, onde as casas são menores ([Guitar Tricks, fórum](https://www.guitartricks.com/forum/t/58172)).
- **Formas 2, 3 e 4:**
  - Na forma 3, muitos tocam as casas de baixo com o dedo 1 e as de cima com o 3.
  - A forma 4 cabe em 4 casas, então dá para usar um dedo por casa.
  - A forma 2 aceita um dedo por casa ou só os dedos 1 e 3.

  Fonte para as três: [Rock Guitar For Dummies](https://www.dummies.com/article/academics-the-arts/music/instruments/guitar/optional-fingerings-for-pentatonic-scales-on-the-guitar-143478).
- **As fontes avisam que dedilhado não é lei:** há várias maneiras certas ([MusicRadar](https://musicradar.com/how-to/how-experimenting-with-your-fingering-can-improve-your-guitar-solos)).

### Para o pai decidir

1. **O que aparece dentro da bolinha da escala?**
   - (a) A nota, como hoje.
   - (b) O dedo.
   - (c) Um botão "Notas / Dedos" na lição.

   **Sugestão:** (c), começando em "Dedos" nas lições de escala.
2. **Qual dedilhado usar nas formas?**
   - "Um dedo por casa" em todas.
   - Ou 1–3 nas formas mais altas no braço, como a forma 3.
3. **Desenho de ajuda.** **Sugestão:** uma mão desenhada com os números 1–4 (e p-i-m-a para a direita), aberta por um botão "?" na legenda.

   Não encontrei fonte de cor padrão para cada dedo, então eu usaria só números, sem cores.

## 2. Sequências para subir e descer a escala

**O que é uma sequência:** um grupo curto de notas, de 2 a 4, repetido a partir de cada nota da escala ([Guitar World](https://www.guitarworld.com/lessons/scale-sequences-15-hot-patterns-will-fire-your-solos)). Os números abaixo são a ordem das notas dentro do desenho (1 = primeira nota da forma).

| Sequência | Como é | Fonte |
| --- | --- | --- |
| Reta (já existe) | Sobe todas as notas e desce todas | — |
| **Grupos de 3** (a que você lembrou) | Subindo: 1-2-3, 2-3-4, 3-4-5… até o topo. Descendo: espelhado. Na pentatônica, com palhetada alternada, cada grupo começa numa direção diferente (⊓ depois V), porque o grupo tem número ímpar de notas. | [Guitar World](https://www.guitarworld.com/lessons/scale-sequences-15-hot-patterns-will-fire-your-solos), [GuitarLessons.com](https://guitarlessons.com/guitar-lessons/lead-guitar/pentatonic-scale-sequencing-3s/) |
| **Grupos de 4** | 1-2-3-4, 2-3-4-5, 3-4-5-6… Descendo: 8-7-6-5, 7-6-5-4… | [Guitar World](https://www.guitarworld.com/lessons/scale-sequences-15-hot-patterns-will-fire-your-solos) |
| **Terças** | "Sobe dois, volta um": 1-3, 2-4, 3-5, 4-6… | [Guitar World](https://www.guitarworld.com/lessons/scale-sequences-15-hot-patterns-will-fire-your-solos) |
| Outras da mesma lista | 1-2-3-1 · 1-2-3-4-5 · 1-2-3-4-3 · 1-2-3-4-5-4-3 · 1-7-1-2-3-4 · terças "serrote" (1-3-4-2, 3-5-6-4) | [Guitar World](https://www.guitarworld.com/lessons/scale-sequences-15-hot-patterns-will-fire-your-solos) |

O que as fontes dizem sobre o uso:
- **Rock e blues:** grupos de 3 e de 4 são os mais comuns, e o de 5 é menos usado. Uma variação é dar uma pausa depois de cada grupo ([Guitar Techniques](https://www.pressreader.com/australia/guitar-techniques/20160831/283046938894632)).
- **Na pentatônica:** grupos de 3 a 7 notas servem para "colocar a escala nos dedos" ([Hub Guitar](https://hubguitar.com/fretboard/pentatonic-scale-sequences-2)).
- **Para soar mais musical:** sequências de terças e tríades ([Premier Guitar](https://www.premierguitar.com/lessons/make-your-sequences-more-musical?rebelltitem=10)).

### Para o pai decidir

1. **Quais sequências entram?** **Sugestão:** reta → grupos de 3 → grupos de 4 → terças, uma por vez, nessa ordem.
2. **Onde entram?**
   - Como passo novo nas lições de escala, depois da reta.
   - Como opção no Praticar.
   - Ou nos dois.

## Como ficaria no app (depois da decisão)

- **Player de escala:** passa a aceitar a ordem das notas (`seq`). Hoje ele só faz a reta: sobe tudo e desce tudo.
- **Mesmo desenho da forma:** a sequência é só outra ordem das mesmas notas, então o braço continua igual e só muda a nota que acende.
- **Dedos:** cada forma ganha os dedos por nota em `FORMS`, seguindo a regra escolhida acima.

## Arpejos, tríades e penta estendida (conferido em 2026-12-10)

O pai pediu de novo: nada inventado. O que está no app agora e de onde vem:

| Desenho | Dedos no app | Fonte |
| --- | --- | --- |
| Notas na mesma casa em cordas vizinhas (arpejos) | o **mesmo dedo, rolando** de uma corda para a outra | [FaChords: Guitar fingering guide](https://fachords.com/guitar-scale-fingering), [Applied Guitar Theory: arpejos](https://appliedguitartheory.com/lessons/major-minor-guitar-arpeggios/) |
| Arpejo largo (5 casas) | indicador na casa mais baixa, mínimo na mais alta, médio no meio, sem mover a mão | [FaChords](https://fachords.com/guitar-scale-fingering) |
| Arpejo de Dó maior em 2 oitavas (corda 5 casa 3 → corda 1 casa 8) | 1-4 · 2 · 2 · 2 · 1-4 (mini-pestana do 2 na casa 5) | [Cifra Club, fórum "Shapes de arpejos: Sugestões de Digitação"](https://forum.cifraclub.com.br/forum/3/95834/) |
| Arpejos de Lá menor (formas 1 e 2) e Dó maior forma 2 | um dedo por casa (sai da regra automática) | iguais aos desenhos com dedos de [Applied Guitar Theory: Am](https://appliedguitartheory.com/arpeggio/a-minor-arpeggio/) e [C](https://appliedguitartheory.com/arpeggio/c-major-arpeggio/) |
| Penta "de ponta a ponta" = **digitação estendida 1** em Lá menor (casas 3 a 12) | só dedos **1 e 3**; slide subindo com o 3, descendo com o 1 | [As Escalas Pentatónicas – Extensões (PDF)](https://datofz89.github.io/ficheiros/guitarra/as_escalas_pentatónicas_extensoes.pdf) |
| Tríades de Dó e de Lá menor (cordas 3-2-1) | dedos escolhidos em 2026-12-10, com o aval do pai (as fontes com dedos bloquearam a leitura): cada posição copia um acorde que ele já toca. Dó: pos.1 3-4-1 (topo da pestana forma de Lá), pos.2 2-1-1 (topo do Fá), pos.3 1-3-2 (Ré aberto). Lá menor: pos.1 1-1-1 (topo da pestana forma de Mi menor), pos.2 2-3-1 (Ré menor aberto), pos.3 3-2-1 (um dedo por casa). Ordem: corda 3, 2, 1 | as notas conferem com [Applied Guitar Theory: tríades](https://appliedguitartheory.com/lessons/major-triads-guitar/) |

JustinGuitar e Fender recusaram a leitura automática (erro 403); não entraram como fonte.

## Níveis 9 e 10 (2026-12-10)

| Desenho | Dedos no app | Fonte |
| --- | --- | --- |
| Arpejos com sétima (C7M, Dm7, G7, Bm7(♭5)) dentro da forma 2 de Dó maior | os **mesmos dedos da escala** (um dedo por casa, casas 7 a 10); nota na mesma casa em cordas vizinhas = o mesmo dedo rolando | método "arpejos dentro do desenho da escala" (Alex Meister, Apostila 1, "Modo Jônico: Arpejos"); notas de [Applied Guitar Theory: arpejos com 7ª](https://appliedguitartheory.com/lessons/major-minor-dominant-7th-arpeggios/) |
| Escala maior 3 notas por corda (7 desenhos) | pela distância entre as 3 notas da corda: meio tom + tom = **1-2-4**; tom + meio tom = **1-3-4**; tom + tom = **1-2-4** abrindo a mão | [R. C. Jach, "3NS: the three fundamental finger patterns"](https://rcjach.github.io/blog/3ns-the-three-fundamental-finger-patterns); desenhos de [Applied Guitar Theory](https://appliedguitartheory.com/lessons/3-notes-per-string-major-scale-patterns/). Para tom + tom as fontes aceitam 1-2-4 ou 1-3-4; ficou 1-2-4 por ser o mais comum e por deixar o 3 livre para a corda seguinte (troca mais rápida) |
| Levada de funk em semicolcheias | palheta para baixo no tempo e no "e", para cima entre eles, sem parar; abafar soltando a pressão da mão esquerda | Guitar World, Premier Guitar ("How to Play Funk Guitar", ex. 4–7), Pickup Music, MusicRadar |

## Níveis 11 a 16 (2026-12-10)

- **Menor harmônica e menor melódica (formas 1–5):** os desenhos são as formas da menor natural (Dó maior) com o Sol trocado por Sol♯ (e, na melódica, também o Fá por Fá♯), como na apostila "Escalas Diatônicas". Os dedos seguem a mesma regra aprovada: janela de 4 casas, um dedo por casa. Quando a nota trocada cai fora da janela, o dedo 1 ou o 4 estica uma casa. No app isso aparece como **anel tracejado laranja** em volta da bolinha, com a legenda "anel tracejado = estique o dedo 1 ou o 4 uma casa". Não achamos fonte que dê dedos diferentes para essas formas; é a regra do "um dedo por casa" aplicada.
- **Modos (dórico, mixolídio, frígio, lídio, lócrio):** são as formas de Dó maior com outra tônica (Wikipedia, "Modo dórico" etc.), então os dedos são os mesmos já aprovados. Na lição toca um som grave fixo na tônica do modo, para o ouvido sentir a diferença.
- **Harmônico tocado (tapped harmonic):** a mão esquerda segura a nota; a direita encosta 12 casas acima, sem apertar (Guitar World, MusicRadar).
- **Harmônico artificial (pinch com o polegar):** as fontes divergem: algumas usam o indicador encostando e o anelar palhetando (violão clássico: classicalguitarshed, Dummies); no rock, a mais comum é o polegar/palheta logo atrás do indicador (Premier Guitar). Ficou o **polegar**, por ser a mais comum na guitarra elétrica e a mais rápida de alternar com a palhetada normal.
- **Pick scrape:** a borda da palheta raspa as cordas graves de cima para baixo (Wikipedia "Pick slide", Guitar World).
- **Sweep de 5 cordas (nível 16):** dedos 4-2-1-3-1 com hammer-on no 4. **Sem fonte confiável** para esta forma exata (a única que achamos foi uma mensagem de fórum do Ultimate Guitar); foi derivada da regra aprovada: um dedo por nota, a pestana rolando com o dedo 1 nas cordas que ficam na mesma casa, e o dedo mais forte livre para a nota de cima, que é a troca mais rápida. O pai pode trocar se achar outra fonte.
- **Anel tracejado em todas as formas:** depois da revisão de design, o anel aparece em qualquer forma em que o dedo 1 ou o 4 sai da janela de 4 casas (modos, arpejos, harmônica, melódica). Na **melódica forma 3** a mão cobre 6 casas (9 a 14), o que é pesado. **Para o pai conferir:** não achamos apostila com outra dedilhação para essa forma. Se quiser, dá para trocar por uma mudança de posição no meio da forma.
- **Arpejo F7M (forma 2):** o dedo 4 rola por 3 cordas na casa 10, porque o arpejo usa os mesmos dedos da escala (método do Alex Meister). Se o pai preferir, trocamos por dedo 3 na corda 4.

## Níveis 17 a 20 (2026-12-10)

- **Tapping na pentatônica (nível 17):** o grupo de 3 notas (a direita bate, puxa para a nota da esquerda, a esquerda martela), como no exercício de iniciante do National Guitar Academy, andando pelas notas de Lá menor pentatônica na corda 1 (5, 8, 10, 12, 15, 17), como na aula do Andy Guitar. A esquerda muda de lugar a cada grupo (1 e 4 no primeiro, 1 e 3 nos outros, pela distância das casas). A ordem dos grupos foi montada no app, não vem pronta de uma fonte.
- **Baixo e acorde (nível 17):** "boom-chuck" do country (Acoustic Guitar, "The Country Boom-Chuck Rhythm"): baixo no 1 e no 3, acorde no 2 e no 4; depois o acorde duas vezes (Artistworks: "bass, down-up"). Só palheta, como o pai decidiu.
- **Escalas diminuta, dominante diminuta e de tons inteiros (nível 18):** fórmulas da Apostila 2 do Alex Meister (T b2 #2 3 #4 5 6 b7 para a dominante diminuta). **O desenho é derivado:** as apostilas trazem só o diagrama em imagem. No app, as notas da escala ficam entre as casas 7 e 11, com o Dó na casa 8, e os dedos são um por casa a partir da 7, com o 4 esticando para a 11. Hub Guitar e Guitar Composer's Toolbox confirmam que essas escalas repetem o mesmo desenho pelo braço. **Para o pai conferir.**
- **Arpejo C7M(9):** as notas do acorde dentro da forma 2 de Dó maior, com os dedos da escala (mesmo método dos arpejos com sétima, Meister).
- **Acordes novos:** C7M(9) x3243x, C9 x3233x, E7(♯9) 076780, G7(13) 3x345x (notas conferidas uma por uma). D♭7 usa a pestana móvel do 7 que já existia. Troca pelo trítono (subV): Fábio Leão, "Harmonia de A a Z", cap. 10. Turnaround I–VI–IV–V e as sequências comuns: apostila "cliqueapostilas" (7º passo, progressões). Acorde com 11ª ficou de fora, porque não achamos um desenho de fonte confiável para iniciante.
- **Chord melody (nível 19):** segurar o Dó e tocar a melodia nas cordas de cima (Premier Guitar; JustinGuitar). O mínimo fica livre para a nota fora do acorde.
- **Escala por clima (nível 19):** descrições de MusicRadar ("Master the modes") e Premier Guitar ("How to hear the modes"): lídio sonhador, frígio escuro/espanhol, dórico menor mais leve, mixolídio blues.
- **Monte sua sequência (nível 19):** a dica "comece na tônica, crie tensão e volte" é do 7º passo da apostila de progressões.
