# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

## 📋 Sobre o projeto

O **GuardAI** é uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
(rodando sobre o **Hermes**) transformada em um **mentor de cibersegurança**.
Em vez de responder direto a uma pergunta sobre código ou infraestrutura, o
agente passa a seguir o raciocínio de um analista de AppSec: entende o
contexto, avalia impacto, probabilidade e severidade, relaciona o achado a
uma técnica do MITRE ATT&CK e só então orienta a correção.

Nenhum modelo foi treinado — o agente aprende exclusivamente a partir dos
arquivos deste repositório (skill, conhecimento e persona).

## 🗂️ Estrutura do repositório

```
guardai/
├── README.md                              # este arquivo
├── app.py                                 # app de teste INTENCIONALMENTE vulnerável (SQL Injection)
├── app_fixed.py                           # versão corrigida (consulta parametrizada)
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md                       # roteiro que o agente segue
│       └── README.md                      # explicação da skill para humanos
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md             # base conceitual (CIA, risco, severidade, CWEs comuns)
│   ├── persona-trecho.md                  # trecho a acrescentar em agent/persona.md
│   └── AGENTS-linha.md                    # linha a acrescentar na tabela de skills do AGENTS.md
└── images/                                # capturas de tela do ambiente de simulação
```

> **Nota**: `persona-trecho.md` e `AGENTS-linha.md` são **trechos para
> adicionar** aos arquivos `agent/persona.md` e `AGENTS.md` já existentes no
> repositório base do DIO Agent — não os substitua inteiramente.

## 🛠️ Como reproduzir

1. **Preparar o ambiente**: instale o Hermes conforme a documentação do
   [repositório base do DIO Agent](https://github.com/digitalinnovationone/dio-agent)
   e clone este repositório (`git clone` ou Download ZIP).
2. **Testar com código vulnerável**: abra um terminal **na pasta do
   projeto** (passo fácil de esquecer — se o Hermes rodar em outro
   diretório, ele não encontra os arquivos) e rode o Hermes. Peça ao agente,
   já com a skill `vulnerability-analysis` ativa, para analisar `app.py` como
   especialista em AppSec.
3. **Corrigir e validar**: peça ao agente para propor a correção (consulta
   parametrizada), compare com `app_fixed.py`, e rode novamente a análise
   para confirmar que o SQL Injection foi mitigado.
4. **Conversar com o agente** sobre outros cenários, por exemplo: *"tenho um
   servidor Ubuntu de laboratório exposto na internet, o que devo
   verificar?"* — e confira se ele pergunta o contexto (é produção ou
   laboratório? há backups?) antes de sugerir qualquer comando.

## 🧪 Resultado da validação

| Cenário | `app.py` (vulnerável) | `app_fixed.py` (corrigido) |
|---|---|---|
| Login legítimo (`admin` / `senha123`) | ✅ Autentica | ✅ Autentica |
| Tentativa de SQL Injection (`admin' --`) | ❌ **Autentica sem senha correta** | ✅ Bloqueado (retorna `None`) |

## 🔎 Exemplo de análise feita pelo agente (resumo)

- **Vulnerabilidade**: SQL Injection (CWE-89);
- **Impacto**: burla de autenticação, possível extração de toda a tabela
  `usuarios` (compromete Confidencialidade e Integridade);
- **Probabilidade**: alta — a falha está em um endpoint de login, público e
  simples de explorar;
- **Severidade**: crítica;
- **Técnica MITRE ATT&CK**: T1190 — Exploit Public-Facing Application;
- **Correção**: substituição da concatenação de strings por consulta
  parametrizada (`cursor.execute(query, (usuario, senha))`).

Veja a análise conceitual completa em
[`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) e
o roteiro da skill em
[`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md).

## 💡 Ideias para evoluir

- Adicionar novas skills para outras classes de vulnerabilidade (XSS, falhas
  de autenticação, exposição de dados sensíveis).
- Integrar a análise a uma ferramenta de varredura estática (SAST) real.
- Expandir `security-basics.md` com mais técnicas do MITRE ATT&CK.

## ⚠️ Aviso

Este projeto tem finalidade educacional, desenvolvido no contexto do desafio
de projeto da plataforma DIO.me. O arquivo `app.py` contém uma vulnerabilidade
introduzida **propositalmente**, apenas para fins de teste e aprendizado —
não representa uma ferramenta de ataque.
