from collections import deque

class Ocorrencia:
    def __init__(self, id_ocorrencia, nome, tipo, descricao, prioridade, status="Aberto"):
        self.id = id_ocorrencia
        self.nome = nome
        self.tipo = tipo
        self.descricao = descricao
        self.prioridade = prioridade
        self.status = status
        self.ordem_chegada = None

    def __str__(self):
        return (f"ID: {self.id} | Nome: {self.nome} | Tipo: {self.tipo} | "
                f"Prioridade: {self.prioridade} | Chegada: {self.ordem_chegada} | "
                f"Status: {self.status}\n  Descrição: {self.descricao}")

class ListaGeral:
    def __init__(self):
        self.dados = []

    def inserir(self, ocorrencia):
        self.dados.append(ocorrencia)

    def listar(self):
        return self.dados

class Fila:
    def __init__(self):
        self.dados = deque()

    def enfileirar(self, ocorrencia):
        self.dados.append(ocorrencia)

    def desenfileirar(self):
        if self.vazia():
            return None
        return self.dados.popleft()

    def vazia(self):
        return len(self.dados) == 0

class Pilha:
    def __init__(self):
        self.dados = []

    def empilhar(self, acao):
        self.dados.append(acao)

    def desempilhar(self):
        if self.vazia():
            return None
        return self.dados.pop()

    def vazia(self):
        return len(self.dados) == 0

    def listar(self):
        return list(reversed(self.dados))

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.tabela = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        posicao = self._hash(key)
        tabela = self.tabela[posicao]
        for par in tabela:
            if par[0] == key:
                par[1].append(value)
                return
        tabela.append([key, [value]])

    def get(self, key):
        posicao = self._hash(key)
        tabela = self.tabela[posicao]
        for k, v in tabela:
            if k == key:
                return v
        return []

    def show(self):
        for i, bucket in enumerate(self.tabela):
            if bucket:
                print(f"  Índice {i}: {[par[0] for par in bucket]}")

def insertion_sort(lista, chave):
    copia = list(lista)
    for i in range(1, len(copia)):
        atual = copia[i]
        j = i - 1
        if chave == 'id':
            while j >= 0 and copia[j].id > atual.id:
                copia[j + 1] = copia[j]
                j -= 1
        elif chave == 'prioridade':
            while j >= 0 and copia[j].prioridade < atual.prioridade:
                copia[j + 1] = copia[j]
                j -= 1
        elif chave == 'nome':
            while j >= 0 and copia[j].nome.lower() > atual.nome.lower():
                copia[j + 1] = copia[j]
                j -= 1
        copia[j + 1] = atual
    return copia

class SistemaOcorrencias:
    def __init__(self):
        self.lista = ListaGeral()
        self.fila = Fila()
        self.hash_nome = HashTable()
        self.hash_tipo = HashTable()
        self.pilha = Pilha()
        self.contador_chegada = 0
        self.proximo_id = 1
        self.ids_existentes = set()

    def gerar_id_unico(self):
        novo_id = self.proximo_id
        self.proximo_id += 1
        return novo_id

    def cadastrar(self, id_ocorrencia, nome, tipo, descricao, prioridade):
        if id_ocorrencia in self.ids_existentes:
            print(f"\n  [!] Já existe uma ocorrência com ID {id_ocorrencia}.")
            return False
        if not (1 <= prioridade <= 5):
            print("\n  [!] Prioridade deve ser entre 1 e 3.")
            return False

        self.contador_chegada += 1
        oc = Ocorrencia(id_ocorrencia, nome, tipo, descricao, prioridade)
        oc.ordem_chegada = self.contador_chegada

        self.lista.inserir(oc)
        self.fila.enfileirar(oc)
        self.hash_nome.insert(nome.lower().strip(), oc)
        self.hash_tipo.insert(tipo.lower().strip(), oc)
        
        self.pilha.empilhar({"acao": "cadastro", "ocorrencia": oc, "msg": f"Cadastro | ID {id_ocorrencia} | {nome}"})

        self.ids_existentes.add(id_ocorrencia)
        print(f"\n  [✓] Ocorrência ID {id_ocorrencia} cadastrada com sucesso.")
        return True

    def listar(self):
        ocorrencias = self.lista.listar()
        if not ocorrencias:
            print("\n  Nenhuma ocorrência cadastrada.")
            return
        print(f"\n  {'='*50}")
        print(f"  Total: {len(ocorrencias)} ocorrência(s)")
        print(f"  {'='*50}")
        for oc in ocorrencias:
            print(f"\n  {oc}")
        print(f"  {'='*50}")

    def atender_fila(self):
        oc = self.fila.desenfileirar()
        if oc is None:
            print("\n  Fila vazia. Nenhuma ocorrência para atender.")
            return
        oc.status = "Atendido"
        print(f"\n  [✓] Atendendo ocorrência mais antiga:")
        print(f"  ID: {oc.id} | {oc.nome} | {oc.tipo} | Prioridade: {oc.prioridade}")
        self.pilha.empilhar({"acao": "atendimento", "ocorrencia": oc, "msg": f"Atendimento (fila) | ID {oc.id} | {oc.nome}"})

    def buscar(self, chave, campo):
        chave_normalizada = chave.lower().strip()
        if campo == "nome":
            resultados = self.hash_nome.get(chave_normalizada)
        else:
            resultados = self.hash_tipo.get(chave_normalizada)

        if not resultados:
            print(f"\n  Nenhuma ocorrência encontrada para '{chave}'.")
            return

        print(f"\n  {'='*50}")
        print(f"  {len(resultados)} ocorrência(s) encontrada(s) para '{chave}':")
        for oc in resultados:
            print(f"\n  ID: {oc.id} | {oc.nome} | {oc.tipo} | Prioridade: {oc.prioridade} | Status: {oc.status}")
            print(f"  Descrição: {oc.descricao}")
        print(f"  {'='*50}")

    def ordenar(self, chave):
        ocorrencias = self.lista.listar()
        if not ocorrencias:
            print("\n  Nenhuma ocorrência para ordenar.")
            return
        ordenadas = insertion_sort(ocorrencias, chave)
        rotulos = {"id": "ID", "prioridade": "Prioridade (maior primeiro)", "nome": "Nome (A → Z)"}
        print(f"\n  {'='*50}")
        print(f"  Ordenadas por {rotulos.get(chave, chave)}:")
        print(f"  {'='*50}")
        for oc in ordenadas:
            print(f"\n  {oc}")
        print(f"  {'='*50}")

    def ver_historico(self):
        historico = self.pilha.listar()
        if not historico:
            print("\n  Nenhuma ação registrada.")
            return
        print(f"\n  {'='*50}")
        print(f"  Histórico (mais recente primeiro):")
        print(f"  {'='*50}")
        for i, item in enumerate(historico, 1):
            print(f"  {i}. {item['msg']}")
        print(f"  {'='*50}")

    def desfazer(self):
        item = self.pilha.desempilhar()
        if item is None:
            print("\n  Nenhuma ação para desfazer.")
            return
            
        acao = item["acao"]
        oc = item["ocorrencia"]

        if acao == "cadastro":
            if oc in self.lista.dados:
                self.lista.dados.remove(oc)
            if oc in self.fila.dados:
                self.fila.dados.remove(oc)
            
            nome_chave = oc.nome.lower().strip()
            if oc in self.hash_nome.get(nome_chave):
                self.hash_nome.get(nome_chave).remove(oc)
                
            tipo_chave = oc.tipo.lower().strip()
            if oc in self.hash_tipo.get(tipo_chave):
                self.hash_tipo.get(tipo_chave).remove(oc)
                
            if oc.id in self.ids_existentes:
                self.ids_existentes.remove(oc.id)
            print(f"\n  [✓] Cadastro desfeito: ID {oc.id} removido do sistema.")
            
        elif acao == "atendimento":
            oc.status = "Aberto"
            self.fila.dados.appendleft(oc)
            print(f"\n  [✓] Atendimento desfeito: ID {oc.id} retornou para o início da fila.")

def menu():
    sistema = SistemaOcorrencias()

    while True:
        print("\n")
        print("  ===== SISTEMA DE OCORRÊNCIAS ACADÊMICAS =====")
        print("  1 - Cadastrar ocorrência")
        print("  2 - Listar todas as ocorrências")
        print("  3 - Atender próxima ocorrência pela fila")
        print("  4 - Buscar ocorrências por nome ou tipo")
        print("  5 - Ordenar ocorrências")
        print("  6 - Ver histórico de ações")
        print("  7 - Desfazer última ação")
        print("  0 - Sair")
        print("  =============================================")

        opcao = input("  Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n  --- Cadastrar Ocorrência ---")
            try:
                id_ocorrencia = sistema.gerar_id_unico()
                print(f"  Senha: {id_ocorrencia}")
                nome = input("  Nome do solicitante: ").strip()
                print("  Tipos disponíveis: Laboratório / Documento / Suporte / Reserva / Equipamento")
                tipo = input("  Tipo: ").strip()
                descricao = input("  Descrição: ").strip()
                prioridade = int(input("  Prioridade (1. Baixa  2. Média  3. Alta): "))
                sistema.cadastrar(id_ocorrencia, nome, tipo, descricao, prioridade)
            except ValueError:
                print("\n  [!] Prioridade deve ser um número inteiro.")

        elif opcao == "2":
            sistema.listar()

        elif opcao == "3":
            sistema.atender_fila()

        elif opcao == "4":
            print("\n  Buscar por:")
            print("  1 - Nome do solicitante")
            print("  2 - Tipo de ocorrência")
            sub = input("  Opção: ").strip()
            if sub == "1":
                chave = input("  Nome: ").strip()
                sistema.buscar(chave, "nome")
            elif sub == "2":
                chave = input("  Tipo: ").strip()
                sistema.buscar(chave, "tipo")
            else:
                print("\n  Opção inválida.")

        elif opcao == "5":
            print("\n  Ordenar por:")
            print("  1 - ID")
            print("  2 - Prioridade (maior primeiro)")
            print("  3 - Nome (A → Z)")
            sub = input("  Opção: ").strip()
            mapa = {"1": "id", "2": "prioridade", "3": "nome"}
            if sub in mapa:
                sistema.ordenar(mapa[sub])
            else:
                print("\n  Opção inválida.")

        elif opcao == "6":
            sistema.ver_historico()

        elif opcao == "7":
            sistema.desfazer()

        elif opcao == "0":
            print("\n  Encerrando o sistema. Até logo!\n")
            break

        else:
            print("\n  [!] Opção inválida.")

if __name__ == "__main__":
    menu()