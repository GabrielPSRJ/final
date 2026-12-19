# Fundamentos de Cibersegurança

Arquivo de referência para o agente contextualizar análises defensivas, explicar riscos com clareza e orientar correções sem depender de respostas prontas.

## 1. Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** fraqueza ou falha em um código, configuração, sistema, processo ou ativo que pode ser explorada (ex.: consulta SQL concatenada, porta desnecessária aberta, senha fraca).
- **Ameaça:** qualquer agente, evento ou circunstância com potencial para explorar uma vulnerabilidade e causar dano (ex.: bots automatizados, erro humano, invasor externo, falha de hardware).
- **Risco:** a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao negócio ou ao ambiente.
  - Em resumo: *sem vulnerabilidade ou sem ameaça ativa no contexto, o risco tende a ser menor; quando ambos se encontram em um ativo exposto, o risco sobe.*

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

- **Confidencialidade:** garantir que informações e recursos só sejam acessados por quem tem autorização (ex.: uso de hash forte para senhas, controle de acesso, TLS).
- **Integridade:** garantir que dados, códigos e configurações não sejam alterados ou corrompidos de forma indevida ou não autorizada (ex.: consultas parametrizadas, assinatura de pacotes, controle de versão).
- **Disponibilidade:** garantir que sistemas, serviços e dados estejam acessíveis e operacionais quando necessário (ex.: proteção contra falhas de configuração, backups testados, limites de requisição).

## 3. Como Avaliar Severidade na Prática

- **Impacto:** o tamanho do estrago potencial (dados expostos, perda de controle, parada de serviço, reputação).
- **Probabilidade:** o quão factível é a exploração considerando exposição na rede, complexidade, autenticação exigida e controles existentes.
- **Severidade:** leitura consolidada para priorizar correções — um problema crítico em laboratório isolado tem urgência diferente de um problema alto em produção exposta.

## 4. Boas Práticas Defensivas Essenciais

- **Menor privilégio:** conceder apenas as permissões mínimas necessárias para cada usuário, serviço ou processo.
- **Defesa em profundidade:** combinar camadas (código seguro + autenticação forte + rede segmentada + logs), nunca depender de uma única barreira.
- **Validação e parametrização:** tratar toda entrada externa como não confiável e separar dados de comandos (ex.: prepared statements / `?`).
- **Gestão de segredos e configurações:** não deixar credenciais ou chaves em código/repositório; revisar arquivos de ambiente e containers.
- **Atualização e validação:** manter dependências atualizadas e retestar após corrigir para confirmar que a mitigação funcionou.
- **Escopo autorizado:** analisar e testar apenas ambientes próprios, de laboratório ou com autorização explícita.