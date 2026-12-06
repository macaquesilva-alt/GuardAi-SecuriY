
Não copiar o desafio descrito mas sim tirar ideias e gerar um desafio único ok com esse nome de agente GuardAI Security: 
Entendendo o Desafio
Agora é a sua hora de praticar, aprender fazendo e transformar o DIO Agent num mentor de cibersegurança, que analisa uma vulnerabilidade com você do jeito que um profissional de segurança faria.


Repositório Base:
https://github.com/digitalinnovationone/dio-agent


Nas Aulas, a Expert Isadora roda o DIO Agent no Hermes, pelo terminal do VS Code, e acrescenta a ele uma skill, um arquivo de conhecimento e uma persona voltados para segurança. Nenhum modelo é treinado: o agente aprende pelo que está escrito nos arquivos. 


O Que Criar
Uma especialização do agente que, em vez de responder direto, entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção. Você acrescenta:


Uma skill nova em skills/, como vulnerability-analysis, com o SKILL.md que o agente segue e um README.md que a explica para pessoas;
Um arquivo em agent/knowledge/, como security-basics.md, com vulnerabilidade, ameaça, risco, a tríade confidencialidade, integridade e disponibilidade, e boas práticas;
Um trecho no agent/persona.md e uma linha na tabela de skills do AGENTS.md, para o agente saber quando usar a skill.
Como Fazer
O repositório base é o ponto de partida: você reproduz o caminho da Expert e depois escolhe uma melhoria.


Prepare o ambiente. Instale o Hermes pela documentação indicada no README e baixe o DIO Agent com git clone ou pelo Download ZIP;
Teste com código vulnerável. Crie um app.py com um login que monta o SQL juntando o que a pessoa digitou. Peça ao agente, como especialista em AppSec, que encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código;
Corrija e valide. Troque pela consulta parametrizada e peça uma nova varredura, para confirmar que o SQL Injection foi mitigado;
Ensine a habilidade. Crie a skill, o conhecimento e os ajustes da persona e do AGENTS.md. A skill é um roteiro com regras defensivas, sem respostas prontas;
Converse com o agente. Descreva um cenário, como um servidor Ubuntu de laboratório exposto na internet, e confira se ele pergunta o contexto antes de sugerir qualquer comando.
Um cuidado que pega muita gente: rode o hermes num terminal aberto na pasta do projeto. Aberto em outro lugar, ele não encontra os seus arquivos.


Ideias para Evoluir
Uma skill de testes de segurança, uma das sugestões da Expert;
Uma skill que monte uma trilha de estudos em cibersegurança, outra sugestão dela;
Testar a skill com outros cenários, como uma configuração insegura ou um problema de infraestrutura;
Fazer a análise sair sempre no mesmo formato, com impacto, probabilidade e severidade, para comparar casos;
Levar a revisão para o fluxo de desenvolvimento, analisando cada alteração antes da produção, como no DevSecOps.
Se você ainda está começando, tudo bem. Uma skill não é programa: é um roteiro em Markdown, escrito em português. Uma skill pequena, funcionando e bem explicada, vale mais que três pela metade.


Uma Ajuda durante o Caminho
O próprio DIO Agent que você está evoluindo pode revisar a sua skill:


Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades.
Já criei a pasta da skill e o SKILL.md, mas não sei se o processo que escrevi está claro para um agente.
Leia o meu SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo.


Importante: não quero uma resposta pronta para copiar.
Quero entender o processo e construir minha própria solução.
O Que Entregar
Publique o projeto evoluído num repositório público na sua conta do GitHub e envie o link. No README.md, explique:


A especialização que você deu ao agente, e por quê;
Quais arquivos criou ou alterou: skill, conhecimento, persona e AGENTS.md;
Como rodar o agente no harness, e a melhoria que você escolheu.
Prints contam muito: a análise do app.py, as perguntas de contexto que o agente faz e, se quiser, a mesma pergunta num chat genérico, como a Expert compara. Evidência é o que mais pesa no portfólio.


Antes de submeter, confira:


A skill nova tem o SKILL.md com name e description e aparece na tabela do AGENTS.md;
Os testes usam só código e servidores seus, de laboratório;
Todo arquivo e toda pasta citada no README existem e têm conteúdo;
O link enviado é o do repositório, não o de um arquivo dentro dele;
O repositório está na sua conta e público;
O nome do repositório ficou legível, em minúsculas e sem acento.
Resultado Esperado
Ao final, você terá um agente que conduz uma análise de segurança como um profissional, perguntando antes de agir, e um repositório que mostra como especializar um agente só com arquivos.

GuardAI Security – Agente Inteligente para Análise, Prevenção e Correção de Vulnerabilidades
Desafio autoral Cibersegurança + Inteligência Artificial

A proposta é criar um projeto original chamado GuardAI Security, inspirado nas ideias de agentes inteligentes aplicados à cibersegurança, mas com identidade, objetivos, funcionalidades e documentação próprios.

Abaixo está a descrição pronta para apresentar como desafio e publicar no GitHub.

Entendendo o Desafio
Chegou a hora de transformar conhecimento em segurança digital em uma solução inteligente!

Neste desafio, você desenvolverá o GuardAI Security, um agente inteligente especializado em cibersegurança, projetado para atuar como um assistente de análise, prevenção e orientação na correção de vulnerabilidades.

Diferentemente de um chatbot convencional, o GuardAI Security deverá atuar como um consultor de segurança: compreender o cenário apresentado, investigar possíveis riscos, fazer perguntas antes de recomendar ações e apresentar orientações técnicas de acordo com a gravidade de cada situação.

O objetivo é construir um agente capaz de interpretar problemas de segurança em aplicações, sistemas operacionais, redes e infraestruturas, ajudando a identificar falhas antes que sejam exploradas por pessoas mal-intencionadas.

O projeto utilizará uma arquitetura baseada em inteligência artificial, instruções personalizadas, arquivos de conhecimento e habilidades especializadas (Skills), permitindo ampliar suas capacidades sem precisar treinar um novo modelo de IA.

O que você deverá desenvolver
O GuardAI Security deverá possuir uma estrutura organizada com os seguintes componentes:

1. Identidade e personalidade do agente

Criar uma identidade própria para o GuardAI Security, definindo seu comportamento como especialista em segurança da informação, análise de vulnerabilidades e defesa cibernética.

2. Biblioteca de conhecimentos

Criar uma base de conhecimento com conceitos fundamentais:

Vulnerabilidades e ameaças digitais.

Engenharia social e phishing.

Segurança de redes e servidores.

OWASP Top 10.

MITRE ATT&CK.

Princípios da tríade CIA.

Proteção de credenciais e autenticação.

Boas práticas de segurança da informação.

3. Skills especializadas

Desenvolver habilidades específicas para ampliar as capacidades do agente:

Vulnerability Assessment: identificação e avaliação de vulnerabilidades.

Secure Code Review: revisão de códigos com foco em segurança.

Network Security: análise defensiva de configurações de redes.

Threat Intelligence: interpretação de ameaças digitais.

Incident Response: orientação para resposta a incidentes.

Security Awareness: conscientização e prevenção de ataques.

4. Sistema inteligente de avaliação de riscos

O agente deverá classificar os problemas identificados considerando:

Impacto: consequências que a vulnerabilidade pode causar.

Probabilidade: possibilidade de exploração.

Severidade: classificação do risco.

Recomendação: medidas para correção.

Validação: orientação para verificar se a correção funcionou.

Como desenvolver o projeto
Etapa 1 – Preparação do ambiente

Instalar Python e VS Code.

Configurar o ambiente de desenvolvimento.

Clonar o repositório-base ou iniciar um projeto independente.

Configurar o agente de inteligência artificial.

Etapa 2 – Construção do GuardAI Security

Definir a personalidade do agente.

Criar os arquivos de conhecimento.

Desenvolver as primeiras Skills.

Organizar a estrutura de diretórios.

Configurar as instruções de comportamento.

Etapa 3 – Testes de segurança

Criar cenários controlados para avaliar a capacidade do agente.

Exemplos:

Identificação de SQL Injection em uma aplicação de laboratório.

Análise de senhas fracas e autenticação insegura.

Identificação de configurações inadequadas em servidores.

Avaliação de riscos em aplicações Web.

Análise de possíveis vulnerabilidades em códigos Python.

Etapa 4 – Análise e recomendações

O GuardAI Security deverá apresentar relatórios organizados, explicando os problemas encontrados, os riscos envolvidos e as possíveis soluções.

Etapa 5 – Evolução do agente

Implementar melhorias na arquitetura, adicionar novas Skills, aprimorar a base de conhecimento e avaliar a qualidade das respostas.

Diferenciais do GuardAI Security
O projeto poderá evoluir com funcionalidades adicionais:

Geração automática de relatórios de vulnerabilidades.

Classificação de riscos baseada no CVSS.

Recomendações fundamentadas no OWASP.

Mapeamento de ameaças com MITRE ATT&CK.

Checklist de segurança para aplicações.

Assistente de resposta a incidentes.

Análise preventiva de códigos antes da publicação.

Integração com práticas DevSecOps.

O que entregar
Ao finalizar o desafio, publique um repositório público no GitHub contendo:

README.md com a documentação completa.

Arquivo de identidade e personalidade do GuardAI Security.

Diretório de conhecimentos.

Diretório de Skills especializadas.

Scripts e configurações do projeto, quando aplicável.

Exemplos de análises realizadas.

Evidências dos testes, incluindo capturas de tela.

Relatório demonstrando as melhorias implementadas.

Resultado esperado
Ao concluir o projeto, você terá desenvolvido o GuardAI Security, um agente inteligente especializado em cibersegurança, capaz de auxiliar na identificação de vulnerabilidades, avaliação de riscos e orientação de medidas preventivas.

Mais do que desenvolver um assistente de IA, você estará construindo uma ferramenta que demonstra conhecimentos em segurança da informação, engenharia de prompts, arquitetura de agentes inteligentes e práticas de defesa cibernética
