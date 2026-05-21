"""
PyInvest - Simulador de Investimento com Análise Estatística
Universidade Presbiteriana Mackenzie - Algoritmos e Programação I
"""

# Importa o módulo math para operações matemáticas, como potência
import math
# Importa o módulo random para gerar números aleatórios, usado nas simulações de FII
import random
# Importa o módulo datetime para trabalhar com datas, como calcular data de resgate
import datetime
# Importa o módulo statistics para cálculos estatísticos, como média e desvio padrão
import statistics
# Importa o módulo locale para formatação de moeda no padrão brasileiro
import locale

# Configura o locale para português brasileiro, permitindo formatação de moeda e datas no padrão brasileiro
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')


def converter_taxa_mensal(taxa_anual):
    """
    Converte taxa anual em taxa mensal usando juros compostos.
    Fórmula: i_mensal = (1 + i_anual)^(1/12) - 1
    """
    # Aplica a fórmula de conversão de taxa anual para mensal usando juros compostos
    # Eleva (1 + taxa_anual) à potência de 1/12 para obter a taxa mensal equivalente
    # Subtrai 1 para obter a taxa efetiva mensal
    return (1 + taxa_anual) ** (1/12) - 1


def validar_entrada(capital, aporte_mensal, prazo_meses):
    """
    Valida se as entradas são positivas.
    Retorna True se válido, False caso não com mensagem de erro.
    """
    # Verifica se o capital inicial é menor ou igual a zero
    if capital <= 0:
        # Imprime mensagem de erro indicando que o capital deve ser positivo
        print(" ERRO: Capital inicial deve ser positivo")
        # Retorna False para indicar entrada inválida
        return False
    # Verifica se o aporte mensal é menor ou igual a zero
    if aporte_mensal <= 0:
       
        print(" ERRO: Aporte mensal não pode ser negativo")
        # Retorna False para indicar entrada inválida
        return False
    # Verifica se o prazo em meses é menor ou igual a zero
    if prazo_meses <= 0:
        # Imprime mensagem de erro indicando que o prazo deve ser positivo
        print(" ERRO: Prazo deve ser positivo")
        # Retorna False para indicar entrada inválida
        return False
    # Se todas as validações passaram, retorna True
    return True


def calcular_total_investido(capital, aporte_mensal, prazo_meses):
    """Calcula o total investido: Capital + (Aporte × Meses)"""
    # Calcula o total investido somando o capital inicial com o produto do aporte mensal pelo número de meses
    return capital + (aporte_mensal * prazo_meses)


def calcular_aliquota_ir(dias):
    """
    Determina a alíquota de IR baseado na tabela regressiva de CDB.
    """
    # Verifica se o prazo é menor ou igual a 180 dias
    if dias <= 180:
        # Retorna alíquota de 22,5% para prazos até 180 dias
        return 0.225  # 22,5%
    # Verifica se o prazo é menor ou igual a 360 dias
    elif dias <= 360:
        # Retorna alíquota de 20% para prazos entre 181 e 360 dias
        return 0.20   # 20%
    # Verifica se o prazo é menor ou igual a 720 dias
    elif dias <= 720:
        # Retorna alíquota de 17,5% para prazos entre 361 e 720 dias
        return 0.175  # 17,5%
    # Para prazos maiores que 720 dias
    else:
        # Retorna alíquota de 15% para prazos acima de 720 dias
        return 0.15   # 15%


def calcular_cdb(capital, aporte_mensal, prazo_meses, cdi_anual, percentual_cdi):
    """
    Calcula CDB com juros compostos e imposto regressivo.
    Taxa = CDI × percentual
    Imposto incide apenas sobre o lucro.
    """
    # Calcula a taxa do CDB multiplicando o CDI anual pelo percentual fornecido
    taxa_cdb = cdi_anual * percentual_cdi
    # Converte a taxa anual do CDB para taxa mensal usando a função auxiliar
    taxa_mensal = converter_taxa_mensal(taxa_cdb)
    
    # Calcula o montante final do capital inicial com juros compostos mensais
    montante_final = capital * ((1 + taxa_mensal) ** prazo_meses)
    
    # Adiciona os aportes mensais ao montante final, calculando o valor futuro dos aportes
    # Fórmula: aporte * ((1 + taxa)^n - 1) / taxa, onde n é o número de meses
    montante_final += aporte_mensal * (((1 + taxa_mensal) ** prazo_meses - 1) / taxa_mensal)
    
    # Calcula o total investido (capital + aportes) para determinar o lucro
    total_investido = calcular_total_investido(capital, aporte_mensal, prazo_meses)
    # Calcula o lucro como a diferença entre o montante final e o total investido
    lucro = montante_final - total_investido
    
    # Calcula a alíquota de imposto de renda baseada no prazo em dias (meses * 30)
    aliquota = calcular_aliquota_ir(prazo_meses * 30)  # Converter meses para dias
    # Calcula o valor do imposto aplicando a alíquota sobre o lucro
    imposto = lucro * aliquota
    
    # Calcula o valor líquido subtraindo o imposto do montante final
    valor_liquido = montante_final - imposto
    
    # Retorna um dicionário com todos os valores calculados: bruto, lucro, imposto, líquido e taxa
    return {
        'bruto': montante_final,
        'lucro': lucro,
        'imposto': imposto,
        'liquido': valor_liquido,
        'taxa': taxa_cdb
    }


def calcular_lci_lca(capital, aporte_mensal, prazo_meses, cdi_anual, percentual_cdi):
    """
    Calcula LCI/LCA com juros compostos.
    Isento de imposto de renda.
    """
    # Calcula a taxa da LCI/LCA multiplicando o CDI anual pelo percentual fornecido
    taxa_lci = cdi_anual * percentual_cdi
    # Converte a taxa anual para mensal usando a função auxiliar
    taxa_mensal = converter_taxa_mensal(taxa_lci)
    
    # Calcula o montante final do capital inicial com juros compostos mensais
    montante_final = capital * ((1 + taxa_mensal) ** prazo_meses)
    
    # Adiciona os aportes mensais ao montante final com juros compostos
    montante_final += aporte_mensal * (((1 + taxa_mensal) ** prazo_meses - 1) / taxa_mensal)
    
    # Retorna um dicionário com os valores calculados; imposto é zero pois é isento
    return {
        'bruto': montante_final,
        'lucro': montante_final - calcular_total_investido(capital, aporte_mensal, prazo_meses),
        'imposto': 0,
        'liquido': montante_final,
        'taxa': taxa_lci
    }


def calcular_poupanca(capital, aporte_mensal, prazo_meses):
    """
    Calcula poupança com rendimento fixo de 0,5% ao mês.
    Isento de imposto de renda.
    """
    # Define a taxa mensal fixa da poupança como 0,5% (0.005 em decimal)
    taxa_mensal = 0.005  # 0,5% ao mês
    
    # Calcula o montante final do capital inicial com juros compostos mensais
    montante_final = capital * ((1 + taxa_mensal) ** prazo_meses)
    
    # Adiciona os aportes mensais ao montante final com juros compostos
    montante_final += aporte_mensal * (((1 + taxa_mensal) ** prazo_meses - 1) / taxa_mensal)
    
    # Retorna dicionário com valores calculados; imposto zero pois poupança é isenta
    return {
        'bruto': montante_final,
        'lucro': montante_final - calcular_total_investido(capital, aporte_mensal, prazo_meses),
        'imposto': 0,
        'liquido': montante_final,
        'taxa': 0.005
    }


def calcular_fii(capital, aporte_mensal, prazo_meses, rentabilidade_mensal):
    """
    Calcula FII com 5 simulações independentes e variação aleatória de ±3%.
    Retorna lista com 5 valores para análise estatística.
    """
    # Inicializa a semente do gerador de números aleatórios para garantir reprodutibilidade
    random.seed()
    # Cria uma lista vazia para armazenar os valores das 5 simulações
    valores_fii = []
    
    # Define a taxa mensal base fornecida pelo usuário
    taxa_mensal_base = rentabilidade_mensal
    
    # Executa 5 simulações independentes para capturar variabilidade
    for _ in range(5):
        # Calcula o montante do capital inicial com juros compostos
        montante = capital * ((1 + taxa_mensal_base) ** prazo_meses)
        # Adiciona os aportes mensais com juros compostos
        montante += aporte_mensal * (((1 + taxa_mensal_base) ** prazo_meses - 1) / taxa_mensal_base)
        
        # Gera uma variação aleatória entre -3% e +3% 
        variacao = random.uniform(-0.03, 0.03)
        # Aplica a variação ao montante calculado
        montante_com_variacao = montante * (1 + variacao)
        
        # Adiciona o valor simulado à lista de valores
        valores_fii.append(montante_com_variacao)
    
    # Retorna a lista com os 5 valores simulados
    return valores_fii


def calcular_estatisticas_fii(valores_fii):
    """
    Calcula estatísticas do FII a partir da lista de 5 simulações.
    """
    # Calcula a média aritmética dos 5 valores simulados
    media = statistics.mean(valores_fii)
    # Calcula a mediana dos valores simulados
    mediana = statistics.median(valores_fii)
    # Calcula o desvio padrão dos valores simulados para medir a variabilidade
    desvio_padrao = statistics.stdev(valores_fii)
    
    # Retorna um dicionário com as estatísticas calculadas e a lista original
    return {
        'media': media,
        'mediana': mediana,
        'desvio_padrao': desvio_padrao,
        'valores': valores_fii
    } 


def formatar_moeda(valor):
    """Formata valor em moeda brasileira usando locale."""
    # Usa a função currency do módulo locale para formatar o valor como moeda brasileira
    # grouping=True adiciona separadores de milhares, symbol=True inclui o símbolo R$
    return locale.currency(valor, grouping=True, symbol=True)


def calcular_data_resgate(prazo_meses):
    """
    Calcula data de resgate a partir da data atual.
    Considerando 30 dias por mês.
    """
    # Obtém a data e hora atuais
    hoje = datetime.datetime.now()
    # Adiciona ao prazo em meses convertido para dias (30 dias por mês) à data atual
    data_resgate = hoje + datetime.timedelta(days=prazo_meses * 30)
    # Retorna a data calculada de resgate
    return data_resgate


def formatar_data(data):
    """Formata data no padrão brasileiro: DD/MM/YYYY"""
    # Usa o método strftime para formatar a data no padrão brasileiro dia/mês/ano
    return data.strftime("%d/%m/%Y")


def criar_barra_ascii(valor, valor_maximo, tamanho_barra=50):
    """
    Cria barra ASCII proporcional ao valor.
    Maior valor = 50 blocos.
    Sem uso de laços.
    """
    # Calcula a proporção do valor em relação ao valor máximo
    proporcao = (valor / valor_maximo) * tamanho_barra
    # Converte a proporção para um número inteiro de blocos
    blocos = int(proporcao)
    # Cria uma string com o número de blocos de █ (caractere de bloco cheio)
    barra = "█" * blocos
    # Retorna a barra ASCII criada
    return barra


def gerar_relatorio(capital, aporte_mensal, prazo_meses, cdi_anual, pct_cdb, 
                   pct_lci, rentabilidade_fii, meta_financeira, 
                   resultados, fii_stats):
    """
    Gera e exibe o relatório profissional formatado.
    """
    # Obtém a data atual para a simulação
    data_simulacao = datetime.datetime.now()
    # Calcula a data estimada de resgate baseada no prazo
    data_resgate = calcular_data_resgate(prazo_meses)
    # Calcula o total investido (capital + aportes)
    total_investido = calcular_total_investido(capital, aporte_mensal, prazo_meses)
    
    # Encontra o maior valor entre os investimentos para usar como escala das barras
    valor_maximo = max(
        resultados['cdb']['liquido'],
        resultados['lci']['liquido'],
        resultados['poupanca']['liquido'],
        fii_stats['media']
    )
    
    # Cria um dicionário com os valores líquidos de cada investimento
    valores = {
        'CDB': resultados['cdb']['liquido'],
        'LCI/LCA': resultados['lci']['liquido'],
        'Poupança': resultados['poupanca']['liquido'],
        'FII': fii_stats['media']
    }
    # Determina qual investimento teve o melhor resultado 
    melhor_investimento = max(valores, key=valores.get)
    
    # Imprime o cabeçalho do relatório com bordas
    print("="*80)
    print("📊 PYINVEST - RELATÓRIO DE SIMULAÇÃO 📊".center(80))
    print("="*80)
    print()
    
    # Seção de informações gerais da simulação
    print("📋 INFORMAÇÕES DA SIMULAÇÃO")
    print("-" * 80)
    # Imprime a data da simulação formatada
    print(f"Data do Relatório: {formatar_data(data_simulacao)}")
    # Imprime a data estimada de resgate
    print(f"Data Estimada de Resgate: {formatar_data(data_resgate)}")
    # Imprime o total investido
    print(f"Total investido: {formatar_moeda(total_investido)}")
    print("-" * 80)
    print()
    
    # Seção de parâmetros de entrada
    print("💰 PARÂMETROS DE ENTRADA")
    print("-" * 80)
    # Imprime o capital inicial formatado como moeda
    print(f"Capital Inicial (R$): {formatar_moeda(capital)}")
    # Imprime o aporte mensal formatado
    print(f"Aporte Mensal (R$): {formatar_moeda(aporte_mensal)}")
    # Imprime o prazo de investimento
    print(f"Prazo (meses): {prazo_meses} meses")
    #imprime o percentual do CDI para CDB
    print(f"Percentual do CDI para CDB: {pct_cdb*100}%")
    # Imprime o percentual do CDI para LCI/LCA
    print(f"Percentual do CDI para LCI/LCA: {pct_lci*100}%")
    # Imprime a rentabilidade do FII
    print(f"Rentabilidade mensal esperada do FII: {rentabilidade_fii*100}%")
    # Imprime a meta financeira formatada
    print(f"Meta Financeira (R$): {formatar_moeda(meta_financeira)}")
    print("-" * 80)
    print()
    
    # Seção de resultados por modalidade de investimento
    print("📈 RESULTADOS POR MODALIDADE")
    print("-" * 80)
    
    # Resultados do CDB
    print(f"🏦 CDB:   {formatar_moeda(resultados['cdb']['liquido'])}")
    # Cria e imprime a barra ASCII proporcional ao valor líquido
    barra_cdb = criar_barra_ascii(resultados['cdb']['liquido'], valor_maximo)
    print(f"Gráfico:   {barra_cdb}")
    print()
    
    # Resultados da LCI/LCA
    print(f"📜 LCI/LCA:  {formatar_moeda(resultados['lci']['liquido'])}")
    # Cria e imprime a barra ASCII
    barra_lci = criar_barra_ascii(resultados['lci']['liquido'], valor_maximo)
    print(f"Gráfico:   {barra_lci}")
    print()

    # Resultados da Poupança
    print(f"🏧 Poupança:  {formatar_moeda(resultados['poupanca']['liquido'])}")
    # Cria e imprime a barra ASCII
    barra_poupanca = criar_barra_ascii(resultados['poupanca']['liquido'], valor_maximo)
    print(f"Gráfico:  {barra_poupanca}")
    print()

    # Resultados do FII
    print(f"📊 FII:   ")
    # Imprime o valor esperado (média das simulações)
    print(f"  Valor Esperado (Média):  {formatar_moeda(fii_stats['media'])}")
    # Imprime a mediana das simulações
    print(f"  Mediana Simulações:   {formatar_moeda(fii_stats['mediana'])}")
    # Imprime o desvio padrão para mostrar a variabilidade
    print(f"  Desvio Padrão:   {formatar_moeda(fii_stats['desvio_padrao'])}")
    # Cria e imprime a barra ASCII baseada na média
    barra_fii = criar_barra_ascii(fii_stats['media'], valor_maximo)
    print(f"Gráfico:   {barra_fii}")
    print("-" * 80)
    print()

    # Seção de análise comparativa
    print("🎯 ANÁLISE COMPARATIVA")
    print("-" * 80)
    # Imprime qual foi o melhor investimento e seu valor
    print(f"Melhor Investimento:    {melhor_investimento} com {formatar_moeda(valores[melhor_investimento])}")
    
    # Análise de meta
    print()
    print("🎯 INDICADOR DE META")
    print("-" * 80)
    # Obtém o valor do melhor investimento
    melhor_valor = valores[melhor_investimento]
    # Calcula o percentual atingido da meta
    percentual_meta = (melhor_valor / meta_financeira) * 100
    
    # Verifica se a meta foi atingida
    if melhor_valor >= meta_financeira:
        # Imprime mensagem de sucesso
        print(f"✅ META ATINGIDA!")
        # Mostra o valor alcançado
        print(f"   Valor alcançado: {formatar_moeda(melhor_valor)}")
        # Mostra a meta
        print(f"   Meta: {formatar_moeda(meta_financeira)}")
       
    else:
        # Calcula quanto falta para atingir a meta
        diferenca = meta_financeira - melhor_valor
        # Imprime mensagem de não atingimento
        print(f"⏳ META NÃO ATINGIDA")
        # Mostra o valor alcançado
        print(f"   Valor alcançado: {formatar_moeda(melhor_valor)}")
        # Mostra a meta
        print(f"   Meta: {formatar_moeda(meta_financeira)}")
        # Mostra quanto falta
        print(f"   Faltam: {formatar_moeda(diferenca)}")
       
    
    print()
    # Imprime o fechamento do relatório
    print("="*80)


def main():
    """Função principal - orquestra a execução do programa."""
    # Imprime o cabeçalho do programa
    print("="*80)
    print("PYINVEST - SIMULADOR DE INVESTIMENTO".center(80))
    print("="*80)
    print()
    
    # Coleta de dados do usuário
    try:
        # Solicita e converte o capital inicial para float
        capital = float(input("💵 Capital inicial (R$): "))
        # Solicita e converte o aporte mensal para float
        aporte_mensal = float(input("💰 Aporte mensal (R$): "))
        # Solicita e converte o prazo em meses para int
        prazo_meses = int(input("📅 Prazo de investimento (meses): "))
        # Solicita o CDI anual, converte para float e divide por 100 para decimal
        cdi_anual = float(input("📊 CDI anual (%): ")) / 100
        # Solicita o percentual do CDI para CDB, converte e divide por 100
        pct_cdb = float(input("📌 Percentual do CDI para CDB (%): ")) / 100
        # Solicita o percentual do CDI para LCI/LCA, converte e divide por 100
        pct_lci = float(input("📌 Percentual do CDI para LCI/LCA (%): ")) / 100
        # Solicita a rentabilidade mensal do FII, converte e divide por 100
        rentabilidade_fii = float(input("📊 Rentabilidade mensal esperada do FII (%): ")) / 100
        # Solicita a meta financeira, converte para float
        meta_financeira = float(input("🎯 Meta financeira (R$): "))
        
    except ValueError:
        # Captura erro se o usuário inserir valores não numéricos
        print(" ERRO: Valores inválidos inseridos")
        # Sai da função sem continuar
        return
    
    # Validar entrada dos dados
    if not validar_entrada(capital, aporte_mensal, prazo_meses):
        # Se validação falhar, sai da função
        return
    
    # Verifica se outros parâmetros são positivos
    if cdi_anual <= 0 or pct_cdb < 0 or pct_lci < 0 or rentabilidade_fii <= 0 or meta_financeira <= 0:
        # Imprime erro se algum parâmetro não for positivo
        print(" ERRO: Todos os parâmetros devem ser positivos")
        # Sai da função
        return
    
    # Calcular os resultados de cada investimento
    cdb_resultado = calcular_cdb(capital, aporte_mensal, prazo_meses, cdi_anual, pct_cdb)
    lci_resultado = calcular_lci_lca(capital, aporte_mensal, prazo_meses, cdi_anual, pct_lci)
    poupanca_resultado = calcular_poupanca(capital, aporte_mensal, prazo_meses)
    # Calcula os valores simulados do FII
    fii_valores = calcular_fii(capital, aporte_mensal, prazo_meses, rentabilidade_fii)
    # Calcula as estatísticas dos valores do FII
    fii_stats = calcular_estatisticas_fii(fii_valores)
    
    # Organizar os resultados em um dicionário
    resultados = {
        'cdb': cdb_resultado,
        'lci': lci_resultado,
        'poupanca': poupanca_resultado
    }
    
    # Gerar e exibir o relatório final
    gerar_relatorio(capital, aporte_mensal, prazo_meses, cdi_anual, pct_cdb, 
                   pct_lci, rentabilidade_fii, meta_financeira, resultados, fii_stats)


if __name__ == "__main__":
    # Executa a função main apenas se o script for executado diretamente
    # (não quando importado como módulo)
    main()
