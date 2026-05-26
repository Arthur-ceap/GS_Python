'''
Arthur Bezerra - 570967
Gustavo Lacerda - 570873
Juan Ferreira - 573855
'''

# =========================================
# SISTEMA DE MONITORAMENTO POR SATÉLITES
# =========================================

def cadastrar_eventos():

    # Listas para armazenamento
    tipos_eventos = []
    paises = []
    regioes = []
    cidades = []

    areas_afetadas = []
    intensidades = []
    ocorrencias = []

    print("="*40)
    print(" SISTEMA DE MONITORAMENTO AMBIENTAL ")
    print("="*40)

    quantidade_eventos = int(input("\nInsira a quantidade de eventos: "))

    for i in range(quantidade_eventos):

        print(f"\n--- Evento {i + 1} ---")

        tipo = input("Tipo de evento: ")
        pais = input("País: ")
        regiao = input("Região: ")
        cidade = input("Cidade: ")

        # Validação da área
        area = float(input("Área afetada (km²): "))

        while area <= 0:
            print("ERRO! A área deve ser maior que zero.")
            area = float(input("Área afetada (km²): "))

        # Validação da intensidade
        intensidade = int(input("Intensidade (1 a 10): "))

        while intensidade < 1 or intensidade > 10:
            print("ERRO! A intensidade deve estar entre 1 e 10.")
            intensidade = int(input("Intensidade (1 a 10): "))

        ocorrencia = int(input("Número de ocorrências: "))

        # Armazenamento nas listas
        tipos_eventos.append(tipo)
        paises.append(pais)
        regioes.append(regiao)
        cidades.append(cidade)

        areas_afetadas.append(area)
        intensidades.append(intensidade)
        ocorrencias.append(ocorrencia)

    return (
        tipos_eventos,
        paises,
        regioes,
        cidades,
        areas_afetadas,
        intensidades,
        ocorrencias
    )

def analisar_dados(
    tipos_eventos,
    paises,
    regioes,
    cidades,
    areas_afetadas,
    intensidades,
    ocorrencias
):

    total_eventos = len(tipos_eventos)

    # Soma total das áreas
    total_areas = 0

    for area in areas_afetadas:
        total_areas += area

    # Média das intensidades
    soma_intensidades = 0

    for intensidade in intensidades:
        soma_intensidades += intensidade

    media_intensidade = soma_intensidades / total_eventos

    # Região com mais ocorrências
    maior_ocorrencia = max(ocorrencias)
    indice_maior_ocorrencia = ocorrencias.index(maior_ocorrencia)

    regiao_mais_ocorrencias = regioes[indice_maior_ocorrencia]

    # Densidade média
    densidade_total = 0

    for i in range(total_eventos):
        densidade_total += ocorrencias[i] / areas_afetadas[i]

    densidade_media = densidade_total / total_eventos

    # Eventos acima da média
    eventos_acima_media = 0

    for intensidade in intensidades:
        if intensidade > media_intensidade:
            eventos_acima_media += 1

    # Evento mais crítico
    pontuacoes = []

    for i in range(total_eventos):
        pontuacao = intensidades[i] + areas_afetadas[i]
        pontuacoes.append(pontuacao)

    maior_pontuacao = max(pontuacoes)
    indice_critico = pontuacoes.index(maior_pontuacao)

    return (
        total_eventos,
        total_areas,
        media_intensidade,
        regiao_mais_ocorrencias,
        eventos_acima_media,
        densidade_media,
        indice_critico
    )

def exibir_relatorio(
    tipos_eventos,
    paises,
    regioes,
    cidades,
    areas_afetadas,
    intensidades,
    resultados
):

    (
        total_eventos,
        total_areas,
        media_intensidade,
        regiao_mais_ocorrencias,
        eventos_acima_media,
        densidade_media,
        indice_critico
    ) = resultados

    print("\n========================================")
    print("        RELATÓRIO DE ANÁLISE")
    print("========================================")

    print(f"\nTotal de eventos registrados: {total_eventos}")

    print("\n----------------------------------------")
    print("Resumo Geral")
    print("----------------------------------------")

    print(f"Área total afetada: {total_areas:.2f} km²")
    print(f"Média de intensidade: {media_intensidade:.2f}")

    print("\n----------------------------------------")
    print("Análises")
    print("----------------------------------------")

    print(f"Região com maior número de ocorrências: {regiao_mais_ocorrencias}")

    print(f"Quantidade de eventos acima da média de intensidade: {eventos_acima_media}")

    print(f"Densidade média de ocorrências: {densidade_media:.2f} ocorrências/km²")

    print("\n----------------------------------------")
    print("Evento Mais Crítico")
    print("----------------------------------------")

    print(f"Tipo: {tipos_eventos[indice_critico]}")

    print(
        f"Local: {cidades[indice_critico]}, "
        f"{regioes[indice_critico]}, "
        f"{paises[indice_critico]}"
    )

    print(f"Intensidade: {intensidades[indice_critico]}")

    print(f"Área afetada: {areas_afetadas[indice_critico]:.2f} km²")

    print("\n========================================")
    print(f"Total de desastres registrados: {total_eventos}")
    print("========================================")

(
    tipos_eventos,
    paises,
    regioes,
    cidades,
    areas_afetadas,
    intensidades,
    ocorrencias
) = cadastrar_eventos()

resultados = analisar_dados(
    tipos_eventos,
    paises,
    regioes,
    cidades,
    areas_afetadas,
    intensidades,
    ocorrencias
)

exibir_relatorio(
    tipos_eventos,
    paises,
    regioes,
    cidades,
    areas_afetadas,
    intensidades,
    resultados
)