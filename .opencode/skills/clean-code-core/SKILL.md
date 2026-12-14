---
name: clean-code-core
description: Aplica os princípios universais de Clean Code (Robert C. Martin) a qualquer código-fonte, independente de linguagem ou framework. Use antes de concluir ou revisar código para garantir legibilidade, coesão, baixo acoplamento, testes, tratamento de erros e performance.
---

# Clean Code Core

> Regras de ouro de *Código Limpo* aplicáveis a qualquer linguagem, framework ou paradigma. A skill é autocontida: define o quê, por quê e como revisar, sem depender de convenções externas.

## 1. Escopo

- Revisar qualquer código-fonte antes de concluir.
- Refatorar sem mudar comportamento observável.
- Servir de checklist objetivo em review.
- Aplicar-se a código novo, legado ou gerado por ferramenta.

## 2. Regras de ouro (universais)

1. **Legibilidade vence esperteza.** Código é lido muito mais vezes do que escrito. Se precisa de comentário para explicar o "o quê", reescreva.
2. **Nomes revelam intenção.** Um nome deve dizer por que existe, o que faz e como usar. Sem abreviações, sem nomes genéricos.
3. **Funções pequenas, uma responsabilidade.** Faça uma coisa, faça bem, faça só isso. Poucos parâmetros; sem flags; sem efeitos colaterais escondidos.
4. **Comentários só para o "porquê".** Código diz "o quê" e "como". Comentário explica decisão, contexto ou armadilha. Proibido código comentado.
5. **Formatação consistente.** Siga o padrão da linguagem/projeto; imports organizados; código relacionado próximo; arquivos pequenos.
6. **Encapsule; não vaze estrutura interna.** Exponha comportamento, não dados crus. Evite cadeias longas de acesso (Lei de Demeter).
7. **Erros explícitos.** Não engula exceções; não oculte falha; não retorne códigos mágicos sem contrato. Falhe cedo e claro.
8. **Isole fronteiras.** Dependências externas (APIs, SDKs, bancos, serviços) ficam atrás de interface/adapter. O núcleo não conhece detalhes.
9. **Testes são rede de segurança.** Refatoração sem teste é aposta. Prefira F.I.R.S.T. e um conceito por teste.
10. **Sem over-engineering.** Abstração só com necessidade real e medida. Duplicação > abstração errada.
11. **Performance preservada.** Refatoração limpa **não altera comportamento observável** nem piora tempo, memória, I/O ou número de chamadas em caminhos críticos.
12. **Honestidade com o código.** Não esconda dívida técnica; não declare "pronto" o que está sujo. Pequenas coisas importam.

## 3. Síntese por capítulo (regra operacional)

| Cap. | Síntese | Regra operacional |
|---|---|---|
| Prefácio/Intro | Pequenas coisas importam; disciplina e honestidade; "WTFs/minuto" como termômetro. | Definition of Done inclui legibilidade; refatorar antes de declarar pronto. |
| 1. Código Limpo | Código é especificação executável; código ruim degrada o produto. | Não entregar "funciona, mas sujo". |
| 2. Nomes | Revelam intenção; pronunciáveis, buscáveis; classes = substantivo, métodos = verbo. | Nome deve dispensar explicação. |
| 3. Funções | Pequenas, uma coisa, poucos parâmetros, sem flags, sem efeito colateral escondido. | Separe comando de consulta. |
| 4. Comentários | Só "porquê"; documentação em API pública; proibido código comentado. | Comentário não compensa código confuso. |
| 5. Formatação | Consistência; imports organizados; proximidade; arquivos pequenos. | Siga o padrão da stack. |
| 6. Objetos/Dados | Encapsular; evitar Lei de Demeter; tipos nomeados em vez de estruturas soltas. | Não exponha representação interna. |
| 7. Erros | Exceções claras; não engolir; contratos explícitos. | Falhe cedo; mensagens úteis sem vazar detalhes internos. |
| 8. Limites | Isolar dependências externas com interface/adapter. | Núcleo não importa SDK/API diretamente. |
| 9. Testes | F.I.R.S.T., AAA, um conceito por teste. | Teste legível é documentação executável. |
| 10. Classes | SRP, coesão, classes pequenas. | Uma razão para mudar. |
| 11. Sistemas | DI; separar construção de uso; configuração explícita. | Sem service locator; sem estado global oculto. |
| 12. Emergência | Testes passam, sem duplicação, expressa intenção, mínimo de classes/métodos. | Simples antes de "esperto". |
| 13. Concorrência | Estado separado; idempotência; locks, retry/backoff. | Concorrência explícita; sem corrida escondida. |
| 14. Refinamento | Transformar ruim em limpo em passos pequenos com testes. | Refatorar incrementalmente. |
| 15–16. Estudos | Refatoração guiada por testes e cheiros. | Não refatorar sem rede de testes. |
| 17. Odores | Checklist de cheiros e heurísticas. | Gate final obrigatório. |

## 4. Nomes

- **Intenção:** `elapsed_time_in_days` > `d`; `is_active` > `flag`.
- **Pronunciável e buscável:** evite `x1`, `tmp`, `data`, `info`, `manager`, `helper`, `util`.
- **Sem desinformação:** não chame de `list` o que é `map`; não chame de `get` o que altera estado.
- **Distinção significativa:** `Product` vs `ProductInfo` vs `ProductData` → escolha um e justifique.
- **Classes = substantivos** (`InvoiceCalculator`); **métodos = verbos** (`calculate_total`); **booleanos = `is/has/can`**.
- **Consistência:** um conceito, um nome em todo o código.
- **Sem codificação de tipo/escopo** no nome (sem `strName`, `m_value`).

## 5. Funções

- **Pequenas.** Prefira até ~20 linhas e um nível de abstração por função.
- **Uma coisa.** Se o nome precisa de "e"/"ou", divida.
- **Poucos parâmetros.** Ideal ≤ 3. Muitos parâmetros → objeto/DTO nomeado.
- **Sem flag arguments.** `render(true)` esconde dois comportamentos → `render_preview()` e `render_final()`.
- **Sem efeitos colaterais escondidos.** Se salva, envia, apaga ou dispara algo, o nome deve dizer.
- **Separe comando de consulta.** Uma função altera estado **ou** responde pergunta, não ambos.
- **Nível único de abstração.** Não misture orquestração com detalhe de baixo nível na mesma função.
- **Extraia até não precisar explicar.** Se você comentaria um bloco, extraia com nome.

## 6. Comentários

- **Permitido:** "porquê" de decisão, contexto de negócio, aviso de armadilha, documentação de API pública.
- **Proibido:** código comentado, comentário redundante, comentário que compensa nome ruim, comentário desatualizado.
- **Regra:** se o comentário descreve o "o quê", reescreva o código; se descreve o "porquê", mantenha.

## 7. Formatação

- Siga o style guide da linguagem/projeto; não invente.
- Imports organizados e sem lixo.
- Código relacionado próximo; distância vertical proporcional ao acoplamento.
- Arquivos pequenos; classes e funções com foco.
- Consistência > preferência pessoal.

## 8. Objetos e estruturas de dados

- **Encapsule.** Exponha comportamento, não campos.
- **Lei de Demeter:** evite `a.get_b().get_c().do_d()`; peça ao vizinho, não ao vizinho do vizinho.
- **Tipos nomeados** (struct/class/record/DTO) em vez de tuplas/arrays posicionais em APIs públicas.
- **Imutabilidade quando possível**; minimize estado mutável compartilhado.

## 9. Tratamento de erros

- **Falhe cedo e claro.** Valide na fronteira; não propague estado inválido.
- **Não engula exceção.** `catch` vazio ou que só loga e segue é dívida.
- **Mensagens úteis** para diagnóstico, **sem vazar** detalhes internos para o usuário final.
- **Contrato explícito:** documente o que a função pode lançar/retornar em caso de erro.
- **Não use exceção para fluxo normal** nem retorno mágico (`-1`, `null` sem contrato) para "erro".
- **Erros de fronteira** (rede, I/O, API externa) são traduzidos para o modelo do núcleo.

## 10. Limites (boundaries)

- Isole **tudo que é externo**: SDK, API, banco, fila, serviço de terceiros.
- Use **interface/adapter** para que o núcleo dependa de abstração, não de detalhe.
- **Não importe** SDK externo diretamente em regra de negócio.
- **Não vaze** modelo externo para dentro do domínio sem tradução.
- **Teste** o adapter isoladamente; o núcleo com dublês.

## 11. Testes

- **F.I.R.S.T.:** Fast, Independent, Repeatable, Self-validating, Timely.
- **AAA:** Arrange, Act, Assert — visualmente separados.
- **Um conceito por teste.** Nome do teste descreve comportamento esperado.
- **Teste comportamento, não implementação.** Evite acoplar a detalhes internos.
- **Sem dependência de rede/tempo real** em teste unitário; use dublês.
- **Teste legível é documentação executável.**

## 12. Classes

- **SRP:** uma razão para mudar.
- **Coesão alta:** campos e métodos contam a mesma história.
- **Classes pequenas:** se não cabe na cabeça, divida.
- **Poucos campos públicos; poucos dependentes** (baixo acoplamento).
- **Evite classe "Deus"**, "Manager", "Helper", "Util" sem escopo claro.

## 13. Sistemas

- **Injeção de dependência:** quem usa não constrói.
- **Separe construção de uso.** `main`/composition root monta; o resto consome.
- **Configuração explícita**, não escondida em singleton/global.
- **Sem service locator** para dependências de negócio.
- **Decisões arquiteturais** documentadas e pequenas; evite big design up front.

## 14. Emergência (regras de Kent Beck adaptadas)

Um design é "emergente" quando, nesta ordem:
1. **Todos os testes passam.**
2. **Sem duplicação** (de conhecimento, não de código literal).
3. **Expressa intenção** (nomes, estrutura, testes legíveis).
4. **Minimiza classes e métodos** (sem over-engineering).

## 15. Concorrência

- **Estado separado por thread/processo**; minimize compartilhamento.
- **Idempotência** em jobs, retries e mensagens.
- **Locks explícitos** e com escopo mínimo; evite deadlock por ordem inconsistente.
- **Retry com backoff** em operações externas.
- **Concorrência explícita**, não acidental (sem corrida escondida).
- **Teste sob concorrência** quando o caminho for crítico.

## 16. Refatoração

- **Passos pequenos**, cada um verde nos testes.
- **Não misture** refatoração com mudança de comportamento no mesmo passo.
- **Preserve contrato público**; se mudar, sinalize e versione.
- **Compare antes/depois** em caminhos críticos: tempo, memória, I/O, número de chamadas.
- **Pare quando estiver limpo**; não refatore por estética.

## 17. Odores e heurísticas (checklist de review)

- CC01: nome genérico ou abreviado.
- CC02: função longa ou com muitos parâmetros.
- CC03: flag argument.
- CC04: código comentado ou comentário explicando "o quê".
- CC05: duplicação de conhecimento.
- CC06: regra de negócio em camada de apresentação/controller.
- CC07: contrato de erro obscuro (retorno mágico, exceção genérica).
- CC08: dependência externa chamada direto no núcleo.
- CC09: I/O ou consulta dentro de loop crítico.
- CC10: `catch` vazio ou que só loga e segue.
- CC11: classe/método com muitas responsabilidades.
- CC12: estado global/singleton oculto.
- CC13: teste ausente para mudança de regra.
- CC14: código gerado por ferramenta não revisado.
- CC15: refatoração sem comparação de métricas em caminho crítico.

## 18. Gate universal (antes de concluir)

- [ ] Nomes expressivos, consistentes e buscáveis.
- [ ] Funções pequenas, uma responsabilidade, sem flags, sem efeito colateral escondido.
- [ ] Sem código comentado; comentários só de "porquê".
- [ ] Formatação consistente com o style guide da stack.
- [ ] Contratos explícitos de erro; sem exceção engolida.
- [ ] Dependências externas isoladas por interface/adapter.
- [ ] Testes relevantes passando e legíveis.
- [ ] Sem estado global oculto; DI onde couber.
- [ ] Sem over-engineering; design expressa intenção.
- [ ] Performance preservada em caminhos críticos (tempo, memória, I/O, chamadas).
- [ ] Refatoração não alterou contrato público sem necessidade.

## 19. Como aplicar em review

1. **Leia o diff inteiro antes de comentar.** Entenda o comportamento esperado.
2. **Comece pelos nomes.** Se nomes estão ruins, o resto fica difícil de avaliar.
3. **Desça para funções.** Tamanho, responsabilidade, parâmetros, efeitos colaterais.
4. **Verifique comentários.** Só "porquê"; sem código comentado.
5. **Cheque fronteiras.** Dependência externa vazando para o núcleo?
6. **Cheque erros.** Exceção engolida, contrato obscuro, retorno mágico?
7. **Cheque testes.** Cobrem a mudança? Legíveis? Um conceito por teste?
8. **Cheque performance em caminho crítico.** Antes/depois comparáveis?
9. **Aplique o gate da seção 18.** Não aprove com item em aberto.
10. **Registre o que ficou de fora.** Dívida explícita > dívida escondida.

## 20. Referência

- Martin, Robert C. *Código Limpo: Habilidades Práticas do Agile Software*. Alta Books.
- Beck, Kent. *Implementation Patterns* (regras de emergência).