from datetime import datetime


def segundos_para_minutos(segundos: float) -> float:
    """Converte segundos para minutos."""
    return segundos / 60


def minutos_para_horas(minutos: float) -> float:
    """Converte minutos para horas."""
    return minutos / 60


def horas_para_dias(horas: float) -> float:
    """Converte horas para dias."""
    return horas / 24


def ler_valor_positivo(mensagem: str, permitir_zero: bool = True) -> float:
    """Solicita um número válido e positivo ao usuário, tratando erros de digitação."""
    while True:
        try:
            # Aceita tanto ponto quanto vírgula como separador decimal
            entrada = input(mensagem).strip().replace(",", ".")
            valor = float(entrada)

            if valor < 0 or (not permitir_zero and valor == 0):
                print("Erro: Por favor, informe um número positivo.")
                continue

            return valor
        except ValueError:
            print("Erro: Entrada inválida. Digite apenas números.")


def registrar_horas(registros: list[dict]) -> None:
    """Registra uma atividade com a quantidade de horas e data/hora atual."""
    descricao = input("Descrição da atividade: ").strip()
    while not descricao:
        print("Erro: A descrição não pode ficar vazia.")
        descricao = input("Descrição da atividade: ").strip()

    horas = ler_valor_positivo("Quantidade de horas: ", permitir_zero=False)
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M")

    registros.append({
        "descricao": descricao,
        "horas": horas,
        "data": data_atual
    })
    print(f"\nSucesso! Registrado: '{descricao}' ({horas:.2f}h) em {data_atual}.")


def exibir_registros(registros: list[dict]) -> None:
    """Exibe todas as horas registradas e calcula o total acumulado."""
    if not registros:
        print("\nNenhuma hora foi registrada ainda.")
        return

    print("\n--- Histórico de Horas Registradas ---")
    total_horas = 0.0

    for indice, item in enumerate(registros, start=1):
        print(f"{indice}. [{item['data']}] {item['descricao']} -> {item['horas']:.2f}h")
        total_horas += item["horas"]

    print("-" * 38)
    print(f"Total acumulado: {total_horas:.2f} horas ({horas_para_dias(total_horas):.2f} dias)")


def exibir_menu() -> None:
    """Exibe o menu principal do sistema."""
    print("\n=== SISTEMA DE HORAS ===")
    print("1. Converter segundos para minutos")
    print("2. Converter minutos para horas")
    print("3. Converter horas para dias")
    print("4. Registrar horas")
    print("5. Ver horas registradas")
    print("0. Sair")


def main() -> None:
    """Função principal que gerencia o fluxo do programa."""
    registros_horas = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            seg = ler_valor_positivo("Digite a quantidade de segundos: ")
            resultado = segundos_para_minutos(seg)
            print(f"Resultado: {seg:.2f} segundos = {resultado:.2f} minutos.")

        elif opcao == "2":
            min_val = ler_valor_positivo("Digite a quantidade de minutos: ")
            resultado = minutos_para_horas(min_val)
            print(f"Resultado: {min_val:.2f} minutos = {resultado:.2f} horas.")

        elif opcao == "3":
            hrs = ler_valor_positivo("Digite a quantidade de horas: ")
            resultado = horas_para_dias(hrs)
            print(f"Resultado: {hrs:.2f} horas = {resultado:.2f} dias.")

        elif opcao == "4":
            registrar_horas(registros_horas)

        elif opcao == "5":
            exibir_registros(registros_horas)

        elif opcao == "0":
            print("Encerrando o sistema. Até mais!")
            break

        else:
            print("Opção inválida! Escolha um número entre 0 e 5.")


if __name__ == "__main__":
    main()