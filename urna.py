# Urna Eletrônica com Segundo Turno e Cadastro Dinâmico
import time as t

senha_sistema = "12"  


t.sleep(2)
def validar_senha():
    tentativa = input("Digite a senha para continuar: ")
    return tentativa == senha_sistema

def cadastrar_candidatos():
    candidatos = {}
    numeroMaxParticipantes = int(input("Digite o número máximo de participantes permitidos: "))
    print("=== Cadastro de Candidatos ===")

    while True:
        if len(candidatos) >= numeroMaxParticipantes:
            print("Número máximo de participantes atingido!")
            break

        nome = input("Digite o nome do candidato (ou 'fim' para encerrar): ").strip()
        if nome.lower() == "fim":
            break

        while True:
            codigo = input(f"Digite um código numérico para o candidato {nome}: ").strip()
            if codigo == "0":
                print("O número '0' não pode ser atribuído a um candidato. Tente outro número.")
                continue
            if codigo in candidatos:
                print("Código já existente. Tente novamente.")
                continue

            candidatos[codigo] = nome
            break

    if len(candidatos) < 2:
        print("É necessário ter pelo menos 2 candidatos.")
        exit()

    return candidatos

def exibir_menu_votacao(candidatos):
    print("\n--- Menu de Votação ---")
    for codigo, nome in candidatos.items():
        print(f"{codigo} - {nome}")
    print("0 - Voto em BRANCO")

def computar_voto(codigo, candidatos, votos):
    if codigo in candidatos:
        votos[codigo] += 1
        print(f"Voto computado para {candidatos[codigo]}.")
    elif codigo == "0":
        votos["branco"] += 1
        print("Voto em branco computado.")
    else:
        votos["nulo"] += 1
        print("Voto NULO computado.")

def realizar_votacao(candidatos):
    votos = {codigo: 0 for codigo in candidatos}
    votos["branco"] = 0
    votos["nulo"] = 0
    votacao_ativa = True

    while votacao_ativa:
        exibir_menu_votacao(candidatos)
        voto = input("Digite o código do seu voto: ").strip()
        computar_voto(voto, candidatos, votos)

        while True:
            if validar_senha():
                print("\n1 - Liberar para novo voto\n2 - Encerrar votação")
                opcao = input("Escolha uma opção: ").strip()

                if opcao in ["1", "2"]:
                    if opcao == "1":
                        break
                    else:
                        votacao_ativa = False
                        break
            else:
                print("Senha incorreta. Tente novamente.")

    return votos

def mostrar_resultados(votos, candidatos):
    total_votos = sum(votos.values())
    total_validos = total_votos - votos["nulo"] - votos["branco"]

    print("\n--- RESULTADO ---")
    print(f"Total de votos: {total_votos}")
    print(f"Votos válidos: {total_validos}")
    print(f"Votos em branco: {votos['branco']} ({(votos['branco']/total_votos*100):.2f}%)")
    print(f"Votos nulos: {votos['nulo']} ({(votos['nulo']/total_votos*100):.2f}%)\n")

    mais_votado = []
    maior_votos = 0

    for codigo, nome in candidatos.items():
        qtd_votos = votos[codigo]
        perc_total = (qtd_votos / total_votos * 100) if total_votos else 0
        perc_validos = (qtd_votos / total_validos * 100) if total_validos else 0
        print(f"{nome} ({codigo}): {qtd_votos} votos - {perc_total:.2f}% do total, {perc_validos:.2f}% dos válidos")

        if qtd_votos > maior_votos:
            maior_votos = qtd_votos
            mais_votado = [codigo]
        elif qtd_votos == maior_votos:
            mais_votado.append(codigo)

    if len(mais_votado) == 1:
        vencedor = candidatos[mais_votado[0]]
        print("\nCandidato ELEITO:", vencedor)
        return None
    else:
        print("\nEmpate detectado entre os mais votados.")
        return mais_votado


print("=== URNA ELETRÔNICA COM SEGUNDO TURNO ===")
if not validar_senha():
    print("Senha incorreta. Encerrando.")
    exit()

candidatos = cadastrar_candidatos()


votos_1turno = realizar_votacao(candidatos)
empatados = mostrar_resultados(votos_1turno, candidatos)

if empatados:
    print("\n=== SEGUNDO TURNO ENTRE OS EMPATADOS ===")
    candidatos_segundo_turno = {codigo: candidatos[codigo] for codigo in empatados}
    votos_2turno = realizar_votacao(candidatos_segundo_turno)
    mostrar_resultados(votos_2turno, candidatos_segundo_turno)
