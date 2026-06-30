Sistema de Ocorrências Acadêmicas

Projeto Integrador de Algoritmos e Estruturas de Dados 2
Prof. Pablo De Chiaro — UniSenac Campus Pelotas

Como executar

Necessário: **Python 3.8+** (sem bibliotecas externas)

O sistema inicia com 4 ocorrências de exemplo já cadastradas, para facilitar os testes.

Menu disponível

1 - Cadastrar ocorrência
2 - Listar todas as ocorrências
3 - Atender próxima ocorrência pela fila
4 - Buscar ocorrências por nome ou tipo
5 - Ordenar ocorrências
6 - Ver histórico de ações
7 - Desfazer última ação
0 - Sair


Estruturas de dados utilizadas

| Estrutura | Classe | Onde é usada |
|---|---|---|
| Lista | `ListaGeral` | Armazena todas as ocorrências cadastradas |
| Fila (FIFO) | `Fila` | Controla a ordem de atendimento |
| Pilha (LIFO) | `Pilha` | Registra o histórico de ações e permite desfazer |
| Hash Table | `HashTable` (x2) | Busca rápida por nome e por tipo |
| Ordenação | `insertion_sort()` | Ordena por ID, prioridade ou nome |



Onde foi usada a Lista?

A classe `ListaGeral` armazena todas as ocorrências cadastradas, na ordem em que chegam. É usada pelo método `Sistema.listar()` para exibir todos os registros e serve de base para a ordenação.

Onde foi usada a Fila?

A classe `Fila` segue o princípio FIFO (First In, First Out): a primeira ocorrência cadastrada é a primeira a ser atendida. O método `cadastrar()` chama `enfileirar()`, e `atender_fila()` chama `desenfileirar()` para remover a ocorrência mais antiga.

Onde foi usada a Pilha?

A classe `Pilha` segue o princípio LIFO (Last In, First Out) e guarda o histórico de ações do sistema (cadastros e atendimentos), através de `empilhar()`. A ação mais recente é a primeira que pode ser desfeita, com `desempilhar()` no método `desfazer()`.

Onde foi usada a Hash Table?

São usadas duas instâncias da classe `HashTable`: `hash_nome` e `hash_tipo`. A função `_hash()` usa o hash nativo do Python (`hash(key) % self.size`) para calcular a posição na tabela. Os métodos `insert()` e `get()` inserem e buscam ocorrências diretamente nessa posição, sem precisar percorrer a lista inteira. Colisões são tratadas por encadeamento (cada posição guarda uma lista de pares chave/valor).

Onde foi usada a ordenação manual?

A função `insertion_sort()` ordena as ocorrências por ID, prioridade ou nome, sem usar `sort()` ou `sorted()` do Python. Uma cópia da lista é criada antes de ordenar, preservando a ordem original de cadastro.

Qual a complexidade das estruturas?

| Operação | Complexidade |
|---|---|
| Inserir na Lista | O(1) |
| Enfileirar / Desenfileirar | O(1) |
| Empilhar / Desempilhar | O(1) |
| Insert / Get na Hash Table | O(1) em média |
| Insertion Sort | O(n²) no pior caso |

Quais foram as principais dificuldades?

Garantir que cada estrutura fosse usada apenas para sua responsabilidade específica (por exemplo, a ordem de atendimento depende da Fila, não da Lista) e tratar corretamente as colisões na Hash Table ao agrupar múltiplas ocorrências sob a mesma chave.

Fluxo do cadastro

Usuário → Menu → Cadastrar
         ↓
   Validação (ID repetido, prioridade 1-5)
         ↓
   Criação do objeto Ocorrencia
         ↓
   ListaGeral → Fila → Hash (nome) → Hash (tipo) → Pilha (histórico)

