nome = input("Digite seu nome: ")

try:
    idade = int(input("Digite sua idade: "))
except ValueError:
    print("Idade inválida. Usando 0 como padrão.")
    idade = 0


import datetime
ano_atual = datetime.datetime.now().year
anos_para_100 = 100 - idade
ano_dos_100 = ano_atual + anos_para_100


print("\n--- Resultados ---")
print(f"Olá, {nome}!")
print(f"Você tem {idade} anos.")
print(f"Você completará 100 anos em torno do ano {ano_dos_100}.")


int main() {
    // 1. DECLARAÇÃO DE VARIÁVEIS
    char nome[50]; // Um array de 50 caracteres para armazenar o nome (string)
    int idade;     // Uma variável inteira para armazenar a idade
    int ano_atual;
    int ano_dos_100;

    // 2. ENTRADA (Input)
    printf("Digite seu nome: ");
    // Lê uma string e armazena em 'nome'. %49s garante que não ultrapasse o limite do array.
    scanf("%49s", nome);


    printf("Digite sua idade: ");
    // Lê um inteiro e armazena no endereço da variável 'idade' (&idade)
    scanf("%d", &idade);
    

    // 3. PROCESSAMENTO
    // Obtém o ano atual do sistema
    time_t t = time(NULL);
    struct tm *tm_info = localtime(&t);
    ano_atual = tm_info->tm_year + 1900; // O tm_year é o ano desde 1900

    // Calcula o ano em que o usuário fará 100 anos
    ano_dos_100 = ano_atual + (100 - idade);

    // 4. SAÍDA (Output)
    printf("\n--- Resultados ---\n");
    // %s para string, %d para inteiro
    printf("Ola, %s!\n", nome);
    printf("Voce tem %d anos.\n", idade);
    printf("Voce completara 100 anos em torno do ano %d.\n", ano_dos_100);

    return 0; // Indica que o programa terminou com sucesso
}



