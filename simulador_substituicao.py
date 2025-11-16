import sys
from collections import deque

def simulador_fifo(quadros_disponiveis, quadros_em_uso, paginas_iniciais):
  quadros_memoria = deque(paginas_iniciais)
  fila_fifo = deque(paginas_iniciais)
  falta_paginas = 0

  print("\n" + "="*50)
  print("---1. SIMULADOR DE SUBSTITUIÇÃO FIFO ---".center(50))
  print("="*50)

  for i, pagina in enumerate(quadros_em_uso):
    hit = False

    if pagina in quadros_memoria:
      hit = True
    if not hit:
      falta_paginas += 1
      if len(quadros_memoria) < quadros_disponiveis:
        quadros_memoria.append(pagina)
        fila_fifo.append(pagina)
      else:
        pagina_para_substituir = fila_fifo.popleft()
        try:
          quadros_memoria.remove(pagina_para_substituir)
          quadros_memoria.append(pagina)
          fila_fifo.append(pagina)
        except ValueError:
          pass

    status = "HIT" if hit else "FAULT"
    quadros_final_fifo = str(list(quadros_memoria))
    print(f"Ref: {pagina} | Quadros: {quadros_final_fifo:<15} | Status: {status}")
  return falta_paginas

def simulador_otimo(quadros_disponiveis, quadros_em_uso, paginas_iniciais):
  quadros_memoria = list(paginas_iniciais)
  while len(quadros_memoria) < quadros_disponiveis:
    quadros_memoria.append(None)
  falta_paginas = 0

  print("\n" + "="*50)
  print("---2. SIMULADOR DE SUBSTITUIÇÃO ÓTIMO ---".center(50))
  print("="*50)

  for i, pagina in enumerate(quadros_em_uso):
    hit = False

    if pagina in quadros_memoria:
      hit = True
    if not hit:
      falta_paginas += 1
      if None in quadros_memoria:
        try:
          indice_vazio = quadros_memoria.index(None)
          quadros_memoria[indice_vazio] = pagina
        except ValueError:
          pass
      else:
        posicao_longe = -1
        substituir_indice = -1
        for j, pagina_atual in enumerate(quadros_memoria):
          try:
            proxima_posicao = quadros_em_uso[i+1:].index(pagina_atual)
            proxima_posicao_index = proxima_posicao + 1 + i
          except ValueError:
            proxima_posicao_index = sys.maxsize
          if proxima_posicao_index > posicao_longe:
            posicao_longe = proxima_posicao_index
            substituir_indice = j
        if substituir_indice != -1:
          quadros_memoria[substituir_indice] = pagina

    status  =  "HIT" if hit else "FAULT"
    mostrar_quadros = [f for f in quadros_memoria if f is not None]
    quadros_final_otimo = str(mostrar_quadros)
    print(f"Ref: {pagina} | Quadros: {quadros_final_otimo:<15} | Status: {status}")
  return falta_paginas

def simulador_lru(quadros_disponiveis, quadros_em_uso, paginas_iniciais):
  quadros_memoria = list(paginas_iniciais)

  ultimo_acesso = {}
  for paginas in paginas_iniciais:
    ultimo_acesso[paginas] = -1

  falta_paginas = 0

  print("\n" + "="*50)
  print("---3. SIMULADOR DE SUBSTITUIÇÃO LRU ---".center(50))
  print("="*50)

  for i, pagina in enumerate(quadros_em_uso):
    hit = False

    if pagina in quadros_memoria:
      hit = True
      ultimo_acesso[pagina] = i
    if not hit:
      falta_paginas += 1
      if len(quadros_memoria) < quadros_disponiveis:
        quadros_memoria.append(pagina)
        ultimo_acesso[pagina] = i
      else:
        lru_time = sys.maxsize
        lru_pagina_para_substituir = -1
        for pagina_atual in quadros_memoria:
          if ultimo_acesso[pagina_atual] < lru_time:
            lru_time = ultimo_acesso[pagina_atual]
            lru_pagina_para_substituir = pagina_atual
        if lru_pagina_para_substituir != -1:
          indice_pagina = quadros_memoria.index(lru_pagina_para_substituir)

          del ultimo_acesso[lru_pagina_para_substituir]

          quadros_memoria[indice_pagina] = pagina
          ultimo_acesso[pagina] = i
    status =  "HIT" if hit else "FAULT"
    quadros_final_lru = str(quadros_memoria)
    print(f"Ref: {pagina} | Quadros: {quadros_final_lru:<15} | Status: {status}")
  return falta_paginas

def dados_usuarios(prompt):
  while True:
    try:
      valores_entrada = input(prompt).strip().replace(' ', ',')
      valores_inteiros = [int(x.strip()) for x in valores_entrada.split(',') if x.strip()]
      if any(x < 0 for x in valores_inteiros):
        print("Erro: A lista deve conter somente números inteios e não pode ser negativo. Tente novamente.")
        continue
      return valores_inteiros
    except ValueError:
      print("Erro: Insira números inteiros validos, separados por virgula ou espaços. Tente novamente.")
    except Exception as e:
      print(f"Erro inesperado: {e}")

def ilustracao_visual(percentual, tamanho=30):
  perc = max(0, percentual)
  blocos_preenchidos = int(tamanho * perc / 100)
  barra = '█' * blocos_preenchidos + '░' * (tamanho - blocos_preenchidos)
  return f"[{barra}]"

def main():
  print("\n" + "="*50)
  print("--- SIMULADOR DE SUBSTITUIÇÃO DE PÁGINAS ---".center(50))
  print("--- Aluna: Camila Ferreira de Almeida ---".center(50))
  print("="*50)

  while True:
    try:
      quadros = int(input("1. Digite o número de quadros de memória: (Exemplo: 4): ").strip())
      if quadros <= 0:
        print("O número de quadros deve ser inteiro e possitivo: ")
        continue
      break
    except ValueError:
      print("Erro: Insira um número inteiro")

  paginas_iniciais = dados_usuarios(
      "2. Se tiver digite as páginas iniciais da memória (separadas por virgulas ou espaços) (Exemplo: 7,4,1): "
  )
  quadros_em_uso = dados_usuarios(
      "3. Digite a sequência desejada (separadas por virgulas ou espaços) (Exemplo: 7,4,1,5,3,7,8,9): "
  )

  total_quadros_em_uso = len(quadros_em_uso)

  print("\n" + "#"*50)
  print("--- DADOS DE ENTRADA ---".center(50))
  print("#"*50)
  print(f"Quadros de memória: {quadros}")
  print(f"Páginas iniciais: {paginas_iniciais if paginas_iniciais else 'Nenhuma'}")
  print(f"Sequência de referências: ({total_quadros_em_uso} refs): {quadros_em_uso}")
  print("#"*50)

  faltas_fifo = simulador_fifo(quadros, quadros_em_uso, paginas_iniciais.copy())
  faltas_otimo = simulador_otimo(quadros, quadros_em_uso, paginas_iniciais.copy())
  faltas_lru = simulador_lru(quadros, quadros_em_uso, paginas_iniciais.copy())

  resultados = {
        "FIFO:": faltas_fifo,
        "ÓTIMO:": faltas_otimo,
        "LRU: ": faltas_lru
    }

  perc_fifo = (faltas_fifo / total_quadros_em_uso) * 100 if total_quadros_em_uso else 0
  perc_otimo = (faltas_otimo / total_quadros_em_uso) * 100 if total_quadros_em_uso else 0
  perc_lru = (faltas_lru / total_quadros_em_uso) * 100 if total_quadros_em_uso else 0

  faltas_minimas = min(resultados.values()) if total_quadros_em_uso > 0 else -1

  print("\n" + "="*80)
  print("--- RESULTADO FINAL CONSOLIDADO ---".center(80))
  print("="*80)
  print(f"| Algoritimo | Falta de páginas | % Faltas | Taxa visual de faltas |")
  print("-"*80)
  #print(f"| FIFO      | {faltas_fifo:<16}| {perc_fifo:6.2f}% |")
  #print(f"| ÓTIMO     | {faltas_otimo:<16}| {perc_otimo:6.2f}% |")
  #print(f"| LRU       | {faltas_lru:<16}| {perc_lru:6.2f}% |")
  print("="*80)

  algoritimo_percentual = {
      "FIFO": (faltas_fifo, perc_fifo),
      "ÓTIMO": (faltas_otimo, perc_otimo),
      "LRU": (faltas_lru, perc_lru)
  }

  for nome, (faltas, perc) in algoritimo_percentual.items():
    ganhador = "🏆" if faltas == faltas_minimas else "  "
    barra_visual = ilustracao_visual(perc, 25)
    print(f"| {ganhador} {nome:<8} | {faltas:<14} | {perc:6.2f}% | {barra_visual:<25}")
  print("="*80)

  if total_quadros_em_uso > 0:
    melhor_algoritmo = [nome + ":" for nome, faltas in resultados.items() if faltas == faltas_minimas]
    print("\n" + "*"*50)
    print("--- ÁNALISE COMPARATIVA ---".center(50))
    if len(melhor_algoritmo) == 1:
      melhor_nome = melhor_algoritmo[0]
      print(f"O algoritimo mais eficiente para essa sequência: ")
      print(f"-> 🏆 {melhor_nome} com {faltas_minimas} faltas de página. 🏆")
    elif len(melhor_algoritmo) == 3:
      print("Houve um empate triplo!")
      print(f" 🏆 Os três algoritmos obtiveram o mesmo resultado de faltas de página {faltas_minimas} 🏆.")
    else:
      melhor_nome_str = ", ".join(melhor_algoritmo)
      print(f"Houve um empate! Os melhores algoritmos foram:")
      print(f"-> 🏆 {melhor_nome_str} com {faltas_minimas} faltas de páginas 🏆")

    print("*"*50)

if __name__ == "__main__":
  main()