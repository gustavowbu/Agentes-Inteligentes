# Avaliação Experimental de Agentes Inteligentes Reativos Simples e Baseados em Modelos



Este projeto realiza uma avaliação e comparação de agentes inteligentes reativos e agentes inteligentes com modelo.



### Objetivo e contexto do projeto



Um agente reativo simples e um agente reativo baseado em modelos são implementados, observados e avaliados no mundo do aspirador de pó. Nele, um agente pode se mover entre salas adjacentes, onde pode haver ou não sujeira. Seu objetivo é aspirar todas as sujeiras, e ele só pode andar para a sala a sua frente, virar para a direita, virar para a esquerda ou aspirar a sua sala atual.



### Estrutura



agent.py -> classe mãe dos agentes
reactive\_agent.py -> agente reativo simples
model\_agent.py -> agente reativo baseado em modelo
direction.py -> classe que implementa a direção do agente
environment.py -> implementação do ambiente
evaluate.py → avaliação e comparação dos agentes
run.py → execução visual



### Como executar



Para executar a avaliação e comparação dos agentes, execute evaluate.py
Para visualizar um agente agindo em um ambiente, execute run.py



Versão do python: 3.14.4



### Como funciona o ambiente



* O ambiente é uma grade 2D.
* Algumas das salas dessa grade possuem sujeira
* Outras possuem obstáculos, e obstáculos podem ser habilitados ou desabilitados.
* Há um agente no ambiente, com posição e direção.
* O ambiente permite que o agente ande para frente, vire para a direita, vire para a esquerda e aspire a sujeira da sua sala.



### Como funcionam os agentes



* Agentes:
Recebem dois sensores. O primeiro, indica se sua última ação funcionou, e ele é útil para o agente saber quando ele tentou andar em uma direção que ele não pode, como para uma parede ou obstáculo, e o segundo indica se há ou não sujeira na sua sala atual.
* Agente reativo simples:
Se vê sujeira, aspira.
Se bate em uma parede, vira para a direita.
Normalmente apenas anda para frente, mas tem uma chance de virar para os lados.
* Agente reativo baseado em modelos:
Encontra um canto da grade.
Em seguida, anda até o final da linha em que está, vai para a linha de baixo e repete.



### Métricas de avaliação



Métrica 1:

&#x20;  +1 ponto para cada sujeira aspirada



Métrica 2:

&#x20;  +1 ponto para cada sujeira aspirada
   -1 ponto para cada passo dado



### Observações



* Testes com ambientes aleatórios e com ambientes fixos para os dois agentes.
* Agentes que passam mais de 1000 passos são terminados.
* Agente simples não é determinístico, pois utiliza fator aleatório.

