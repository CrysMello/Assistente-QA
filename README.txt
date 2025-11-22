Uma aplicação desktop inteligente em Python que auxilia profissionais de Quality Assurance na análise de documentos de negócio e geração automática de casos de teste em formato Gherkin, com exportação para Excel.

🎯 Status do Projeto
✅ EXECUTÁVEL JÁ GERADO - PRONTO PARA USO

O arquivo executável (Assistente_QA.exe) já foi compilado e está disponível. Você não precisa executar comandos de instalação - basta usar o executável diretamente.

🚀 Começo Rápido
Para Usar o Programa (Recomendado):
Baixe o executável da pasta dist/

Execute Assistente_QA.exe

Use o Assistente de QA - não requer instalação ou dependências

Para Desenvolvedores (Apenas se Modificar o Código):
bash
# APENAS se for alterar o código fonte!

pip install pandas openpyxl python-docx PyPDF2 pyinstaller

python -m PyInstaller --onefile --windowed Assistente_QA.py

📋 Funcionalidades do Assistente de QA
📄 Análise Multi-formatos: Processa documentos TXT, PDF e DOCX

🤖 Geração Inteligente: Cria casos de teste aplicando técnicas de teste

📊 Relatórios Estruturados: Exporta para Excel com organização profissional
SSS
🎯 Abordagens de Teste:

Casos positivos (fluxo principal/happy path)

Casos negativos (tratamento de erros)

Casos de borda (testes de limite)

🖥️ Interface Simplificada: Design intuitivo para QA

🎮 Como Usar o Assistente
Fluxo de Trabalho:
Execute Assistente_QA.exe

Carregue o documento de requisitos (TXT, PDF ou DOCX)

Gere casos de teste automaticamente

Exporte para Excel para documentação

Estrutura do Relatório Gerado:
Caso de Teste	Dado	Quando	Então
CT01_01 - Login - Fluxo Válido	Dado usuário registrado	Quando insere credenciais corretas	Então acesso é concedido
🧪 Casos de Uso no QA
Documento de requisitos:

text
O sistema deve validar credenciais de login.
O usuário deve poder recuperar senha.
Deve ser possível fazer logout seguro.
Casos gerados automaticamente:

CT01_01 - Validar credenciais - Login válido

CT01_02 - Validar credenciais - Credenciais inválidas

CT01_03 - Validar credenciais - Campos vazios

CT02_01 - Recuperar senha - Email válido

CT02_02 - Recuperar senha - Email inválido

...e mais casos completos

🔧 Tecnologias do Assistente
Python 3.8+ com interface Tkinter

Pandas para processamento de dados

OpenPyXL para relatórios Excel

Python-DOCX para documentos Word

PyPDF2 para análise de PDFs

PyInstaller para distribuição

📁 Estrutura do Projeto
text
assistente-qa/
├── Assistente_QA.py          # Código fonte do assistente
├── dist/
│   └── Assistente_QA.exe     # 🎯 ASSISTENTE PRONTO
└── README.md
💡 Benefícios para QA
✅ Vantagens:
Economia de tempo na criação de casos de teste

Padronização na documentação de testes

Cobertura completa com múltiplas técnicas

Facilidade de uso sem conhecimentos técnicos

Portabilidade - funciona sem instalação

🎯 Para Analistas de Teste:
Gera estrutura Gherkin

Organiza casos por funcionalidade

Aplica best practices de teste

Exporta para ferramentas de gestão

⚠️ Informações Importantes
✅ O que o Assistente FAZ:
Analisa documentos de requisitos automaticamente

Gera casos de teste estruturados em Gherkin

Aplica técnicas de teste consolidadas

Exporta para Excel para documentação

🔄 Quando recompilar (APENAS se):
Modificar o código fonte Assistente_QA.py

Adicionar novas funcionalidades ao assistente

Atualizar técnicas de análise de QA

Corrigir ou melhorar o sistema

🚫 O que NÃO é necessário:
Conhecimento de programação para usar

Instalação de Python ou bibliotecas

Configuração complexa

Executar comandos (para uso normal)

## Solução de Problemas
Assistente não inicia:

Verifique se o arquivo Assistente_QA.exe está completo

Execute como administrador se necessário

Problemas com documentos:

Verifique se o arquivo não está corrompido

Teste com formato TXT para verificação

Confirme que o documento tem requisitos claros

Erro ao exportar Excel:

Feche arquivos Excel abertos antes de exportar

Verifique permissões de escrita na pasta

<div align="center">
* ASSISTENTE DE QA PRONTO!
Execute o Assistente_QA.exe e otimize seu processo de QA!

⚡ Comandos de desenvolvimento são necessários APENAS se modificar Assistente_QA.py

Foque na análise de qualidade, deixe a documentação conosco!

</div>
