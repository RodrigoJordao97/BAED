from pilha_garagem import PilhaGaragem
from fila_box import FilaBox
from lista_orcamento import ListaOrcamento
from arvore_busca_de_placas import ArvoreVeiculos


print("===== 1. PILHA (Garagem) =====")
garagem = PilhaGaragem(capacidade=3)
garagem.estacionar("AAA-1111", "Gol")
garagem.estacionar("BBB-2222", "Uno")
garagem.estacionar("CCC-3333", "Civic")
print("Quarto carro cabe?", garagem.estacionar("DDD-4444", "Onix"))  # False: cheia
garagem.exibir_vaga()

liberado, manobrados = garagem.manobrar_ate_placa("AAA-1111")
print("Carro liberado:", liberado.placa)
print("Carros que saíram do caminho:", [c.placa for c in manobrados])
print()


print("===== 2. FILA (Box) =====")
fila = FilaBox()
fila.enfileirar("AAA-1111", "Gol", "Troca de óleo")
fila.enfileirar("BBB-2222", "Uno", "Alinhamento")
fila.enfileirar("CCC-3333", "Civic", "Freios")
fila.listar_fila()

atendido = fila.chamar_proximo()
print("Atendido agora:", atendido.placa)
fila.listar_fila()
print()


print("===== 3. LISTA ENCADEADA (Orçamento) =====")
orcamento = ListaOrcamento()
orcamento.adicionar_item(1, "Óleo do motor", 80.00)
orcamento.adicionar_item(2, "Filtro de ar", 45.50)
orcamento.adicionar_item(3, "Mão de obra", 120.00)
orcamento.exibir_orcamento()

print("Removendo item 2...")
orcamento.remover_item(2)
orcamento.exibir_orcamento()
print()


print("===== 4. ÁRVORE (Busca de placas) =====")
arvore = ArvoreVeiculos()
arvore.registrar_revisao("MMM-5555", "Gol", "Troca de óleo")
arvore.registrar_revisao("CCC-3333", "Civic", "Freios")
arvore.registrar_revisao("TTT-9999", "Onix", "Alinhamento")
arvore.registrar_revisao("CCC-3333", "Civic", "Troca de pneus")  # mesma placa

print("Lista em ordem alfabética:")
arvore.listar_em_ordem()

achado = arvore.buscar_por_placa("ccc-3333")
print("Busca CCC-3333:", achado.modelo, "->", achado.revisoes)
print("Busca ZZZ-0000:", arvore.buscar_por_placa("ZZZ-0000"))
