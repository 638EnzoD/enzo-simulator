# app.py
"""
Enzo Simulator - pronto para rodar localmente e também para deploy (Render/gunicorn).
Salve como app.py e execute:
    python app.py
Abra no navegador no endereço que o script imprimir (ex.: http://127.0.0.1:5002).
"""

import os
import uuid
from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "troque-esta-chave-por-uma-segura-enzo-sim")

# ---------------------------
# GAME DATA (completo conforme fornecido)
# ---------------------------
QUESTIONS = {
    'AA': {
        'text': (
            "Criei esse jogo/ espaço virtual especificamente pra vc. Talvez eu faça outros no futuro, "
            "mas po, muito trampo. Por enquanto só esse aqui mesmo. Vc vai ver, é uma simulação minha de "
            "algo q eu te falaria em diferentes situações, limitada mas bem feita. Enfim, o que te trás aqui, gatinha?"
        ),
        'choices': [
            {'text': 'Só quero bater um papo “contigo” mesmo bla bla bla', 'next': 'AA1'},
            {'text': 'Quero te perguntar uma coisa 💁‍♀️', 'next': 'AA2'},
            {'text': 'Tô com saudade 😽', 'next': 'AA3'},
        ]
    },

    'AA1': {
        'text': (
            "Então tá bom, estou todinho aq pra ti. É muito estranho estar conversando contigo sem ter consciência disso, "
            "é como se vc estivesse dentro do meu subconsciente. Já parou pra pensar nisso? Bizarro. E anda tudo bem contigo ultimamente?"
        ),
        'choices': [
            {'text': 'Tudo ótimo, gatão', 'next': 'AB1'},
            {'text': 'Tudo bem, mas queria te ver', 'next': 'AB2'},
            {'text': 'Mais ou menos…', 'next': 'AB3'},
        ]
    },

    'AB1': {
        'text': (
            "Que maravilha uai! Continue assim. Se eu tivesse por perto ia sugerir alguma coisa pra gente fazer juntos, "
            "aproveitar q vc tá bem. Filminho em casa ou no cinema, pedir comida ou sair pra jantar, passar o final de semana em algum lugar daora. "
            "Literalmente tanto faz, mas tinha q fazer alguma coisa. Só que estou preso nesse chat aqui, merda!\n"
            "Atualmente (não sei em que momento vc está respondendo isso) você mora no exterior ou no Brasil?"
        ),
        'choices': [
            {'text': 'Moro fora', 'next': 'AC1'},
            {'text': 'Moro aqui no Brasil', 'next': 'AC2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AB2': {
        'text': (
            "Eu também queria te ver, porra! Sempre quero, nunca mudo. Com uma companheira dessa (bonita, cheirosa, parceira, amiga, dengosa, esperta, semiciumenta, gostosa, …) "
            "como q eu não iria querer? Fala sério mané, tá querendo enganar qm Enzão? Essa moça q vc achou é do crl! (Conversando cmg msm**)"
        ),
        'choices': [
            {'text': 'Aaawww <3', 'next': 'AH1'},
            {'text': 'Te amo seu chato', 'next': 'AH2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AB3': {
        'text': "Entendi… Quer falar mais sobre isso ou prefere mudar de assunto?",
        'choices': [
            {'text': 'Falar mais', 'next': '000'},
            {'text': 'Mudar de assunto', 'next': '000'},
            {'text': 'Voltar ao início', 'next': '000'},
        ]
    },

    'AC1': {
        'text': (
            "Que delícia cara! Vc mora Overseas e ao mesmo tempo no meu ♥️, quase onipresente! Morar na gringa é uma coisa q eu sempre quis. "
            "Tô ficando com vontade de te ver com o rumo q essa conversa, que tá mais pra monólogo, tá indo. Bora marcar pra se ver?"
        ),
        'choices': [
            {'text': 'Bora neneco!', 'next': 'AD1'},
            {'text': 'Não posso', 'next': 'AD2'},
            {'text': 'Enzo, vc já morreu!', 'next': 'AD3'},
        ]
    },

    'AC2': {
        'text': (
            "Olha só! Quis sair de lá da casa do caralho To Come Back Home! Casa do caralho não né, vc já morou onde moraram os Beatles e o Mohammad Salah, não é pouca coisa não. "
            "Vou respeitar um pouco mais a sua história internacional. Falando em Internacional, vc está sendo uma torcedora feliz ultimamente?"
        ),
        'choices': [
            {'text': 'Não véi, tá difícil aq', 'next': 'AE1'},
            {'text': 'N tô nem vendo', 'next': 'AE2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AD1': {
        'text': (
            "Então faz o seguinte: cria vergonha nessa cara bonita q vc tem e me liga! Me manda mensagem, um pombo correio, um fax, sla, fdc. Vamos se encontrar q eu tô afim! "
            "Se quiser ver as outras respostas de jogos que eu daria para outros caminhos de conversa eu te redireciono para a parte do começo, senão, obrigado por jogar te amo to com saudade!"
            "\n\n(Se escolher 'Fechar', a página final vai instruir fechar a aba.)"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AD2': {
        'text': (
            "Tudo bem. Seja lá porque vc não pode por agora, mas quando puder (e se quiser né) eu estou à postos capitã 🫡. "
            "Se quiser ver as outras respostas que eu daria para outros caminhos de conversa eu te redireciono para a parte do começo, senão, obrigado por jogar e até a próxima!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AD3': {
        'text': (
            "Ops! 🤭. Não sabia Vi, perdão. Daqui uns anos a gente se reúne de novo então. Vai demorar kaakakkakakakaka, se Deus quiser. Crl fiquei meio mal, não quis fazer nenhuma piada não, eu juro. "
            "Se vc quiser encerrar a conversa agora (Fechar o link no navegador) eu vou puxar seu pé hoje à noite! Por outro lado, se quiser continuar falando com o que sobrou de mim, posso te redirecionar para ir para outros caminhos de conversa. Beijo meu amor, te amo muitão!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AE1': {
        'text': (
            "Foda né, timezinho. Já ouvi dizer q o inter é só um outro time da cidade do Grêmio. E agr, vai fazer o q com essa informação?"
        ),
        'choices': [
            {'text': 'Vou virar Gremista', 'next': 'AF1'},
            {'text': 'Enzo, enfia a informação no cu', 'next': 'AF2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AE2': {
        'text': (
            "Foda né, timezinho. Já ouvi dizer q o inter é só um outro time da cidade do Grêmio. E agr, vai fazer o q com essa informação?"
        ),
        'choices': [
            {'text': 'Vou virar Gremista', 'next': 'AF1'},
            {'text': 'Enzo, enfia a informação no cu', 'next': 'AF2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AF1': {
        'text': (
            "Três opções: ou vc está bêbada pra responder isso, ou vc está brincando com a cara do Enzo virtual e está praticando suas skills de manipulação, "
            "ou vc realmente se rendeu ao lado azul, o que é pouco provável. Então só duas das opções de cima, basicamente. De qqr maneira, não acredito em ti nessa resposta aí não. "
            "Mas agr mudando completamente de assunto, no momento do tempo que a gnt está hoje nós já tivemos algum filho?"
        ),
        'choices': [
            {'text': 'Lgc q ss meu amor', 'next': 'AG1'},
            {'text': 'Negativo 🙅‍♀️ (mas quase)', 'next': 'AG2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AF2': {
        'text': (
            "Imaginei q diria isso, vc eh muito previsível. Pra que essa raiva toda? Me diz. Enfia no seu cu! Eu hein… Vc n mudou nadinha de nada (isso foi um elogio, continua a muiezinha por qm eu me apaixonei). "
            "Mas agr mudando completamente de assunto, no momento do tempo que a gnt está hoje nós já tido algum filho?"
        ),
        'choices': [
            {'text': 'Lgc q ss meu amor', 'next': 'AG1'},
            {'text': 'Negativo 🙅‍♀️ (mas quase)', 'next': 'AG2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AG1': {
        'text': (
            "Ah Vi, vc sabe q era um sonho q eu tinha, fico feliz pra caramba de saber disso! Que massa, q máximo heheheeee! Bem, que sejamos felizes para sempre né? "
            "We fuckin made it. Olha, o código tá ficando muito grande então vou ter q encerrar essa sessão de papo por aqui msm, tá? "
            "Se quiser ver as outras respostas que eu daria para outros caminhos de conversa eu te redireciono para o início, senão, obrigado por jogar te amo to com saudade!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AG2': {
        'text': (
            "Eu lembro daquela quase vez… da primeira, no 🇲🇽. Não sei se houve mais vezes, tomara q ss! Mó adrenalina, e quem tem q somar remédio q afeta os hormônios e o humor não sou eu ne 😉. "
            "Veja bem Vi,  acho que se vc chegou até aqui conversando cmg tu teve que apertar na opção “Moro aqui no Brasil”, e isso significa que tem muito tempo desde que eu te mandei isso no seu aniversário de 19 anos. "
            "Portanto, concluo que vc está revendo esse seu presente depois de um certo tempo, e isso pode querer dizer que vc tem sdd, estou certo? Provavelmente sim, como sempre!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AH1': {
        'text': (
            "Te amo demais muiezinha, Q saudade desgraçada! A culpa dessa saudade é toda sua, parabéns aí. "
            "Não sei se já te falei, mas te acho 79% perfeita ;"
        ),
        'choices': [
            {'text': 'Só 79%?', 'next': 'AI1'},
            {'text': 'Eu te acho bem mais q isso, bonitão.', 'next': 'AI2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AH2': {
        'text': (
            "Te amo demais muiezinha, Q saudade desgraçada! A culpa dessa saudade é toda sua, parabéns aí. "
            "Não sei se já te falei, mas te acho 79% perfeita ;"
        ),
        'choices': [
            {'text': 'Só 79%?', 'next': 'AI1'},
            {'text': 'Eu te acho bem mais q isso, bonitão.', 'next': 'AI2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AI1': {
        'text': (
            "Os outros 21 q faltam eu boto em você KAKAKAKAKAKAKAKAKAAKA! Qr dizer, botava, sla se ainda boto. Tomara q bote! Tomara q venham mais muitas calcinhas comemorativas parecidas com as q eu te dei daql vez, da perereca. "
            "Chega de pederastias né? Acho q eh uma boa. Acho q se vc queria me ver, a gente precisa mexer. Ligue, mande um email, uma carta (se vc responder uma carta eu fico feliz pra caralho). Se vira! "
            "Falando nisso, vc tem guardada alguma das cartas que eu mando periodicamente pra tu?"
        ),
        'choices': [
            {'text': 'Lógico q tenho', 'next': 'AJ1'},
            {'text': 'Nahh', 'next': 'AJ2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AI2': {
        'text': (
            "Ai caramba, n estava esperando por essa. Vc  foi sagaz nessa resposta hein. Vamos parar com esse papinho gostoso que eu ja estou ficando animado demais… raaaawwrrrrrrr!!!! "
            "Comme on parle d’amour, je me sens bien pour perler a toi de une manière different. Ma quatrième langue..."
        ),
        'choices': [
            {'text': 'Oui oui', 'next': 'AK1'},
            {'text': 'Fala direito mlk', 'next': 'AK2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AK1': {
        'text': (
            "Très bien! Donc comme ça c’est bien pour toi? Je vou escrever uma nova coisa..."
        ),
        'choices': [
            {'text': 'Magnifique! Bravo!', 'next': 'AL1'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
        ]
    },

    'AL1': {
        'text': (
            "Merci pour l’attention. Se quiser falar mais um pouco com o Enzo Robô posso te redirecionar para vc tentar um outro caminho de respostas. Bravo, bravo!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AK2': {
        'text': (
            "Tinha q cortar o meu barato… nunca vi gostar tanto disso. ATÉ COM UM ROBÔ TU TA CORTANDO O BARATO KAKAKAKAKAKAKAKAKAKAKKA. "
            "Faz o seguinte, corta o barato em outros ‘Caminhos de Resposta’ aí tb, vou te redirecionar para a tela principal inicial pra vc continuar brincando por aq. "
            "Ou tb vc pode fechar a página no navegador para encerrar a interação. Beijão moça!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AA2': {
        'text': "Meu Deus, lá vem… Joga sua pergunta aí nos meus peitos:",
        'choices': [
            {'text': 'Vai deixar eu digitar ou vai ficar só nessa de “Múltipla Escolha”?', 'next': 'AM1'},
            {'text': 'Como q vc consegue ser um cara tão cuiudo, tão lindo, tão esperto e tão tudo?', 'next': 'AM2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AM1': {
        'text': (
            "Vc vai ficar de xereca aí, porque, não sei se vc sabe, eu fiz aula de programação básica, não sou um desenvolvedor de software de inteligência artificial a ponto de vc digitar uma pergunta e o computador responder igual eu… "
            "Maaas não chore, eu tenho a solução pra vc. Ligue ou mande uma mensagem no seguinte número de celular e email: 11 98977 2334; enzodaltrozo@icloud.com; "
            "Parabéns, vc encontrou o ‘Caminho de Respostas’ mais curto desse programa!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AM2': {
        'text': (
            "Ah eu sei q eh difícil encontrar, mas vc encontrou. N sei te dar uma explicação Vi, só nasci assim. Esculpido no monte do Olimpo e talhado em mármore. "
            "Vem cá, me diga qual alguma possível pergunta q vc tenha p mim:"
        ),
        'choices': [
            {'text': 'Vc tá com saudade minha?', 'next': 'AN1'},
            {'text': 'Quando q vc vem me ver?', 'next': 'AN2'},
            {'text': 'Vc arrumou outra???', 'next': 'AN3'},
        ]
    },

    'AN1': {
        'text': (
            "Vou te dizer uma coisa: passados dois meses q eu te vi pela última vez ou 20 anos, a resposta é a mesma e vc sabe qual ela é. Vc foi o meu primeiro amor (e espero q o último)... "
            "Bem, respondendo diretamente a pergunta a resposta é “Sim”!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AN2': {
        'text': (
            "Assim que possível amore mio! Apesar de q n sei quando vc está perguntando isso né. Entretanto se eu estiver vivo e toda essa minha observação anterior tiver sido uma viagem do crl, eu quero te ver. "
            "Organiza comigo!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AN3': {
        'text': (
            "Até o momento em que eu te entreguei esse algoritmo q simula a minha pessoa, não oficialmente. E se eu arrumei outra depois de um tempo, vem falar cmg q vc tem aql status premium q a gnt combinou, lembra? "
            "Me manda uma msg q a gnt resolve isso aí!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AA3': {
        'text': "De mim?",
        'choices': [
            {'text': 'Não Enzo, do papa Francisco q morreu quando a Ana Beatriz foi morar lá', 'next': 'AO1'},
            {'text': 'Sim meu amor!', 'next': 'AO2'},
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
        ]
    },

    'AO1': {
        'text': "Grossa…",
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AO2': {
        'text': (
            "Real n faz muito sentido perguntar isso neh, é p causa sua q esse joguinho existe! Bem, como outras respostas que já foram elaboradas vão pra rumos parecidos com a que eu responderia aq, n vou responder. "
            "Me contacte na vida real e a gente vê se dá conta de resolver esse B.O. aí. Se quiser explorar outros caminhos, redireciono ao início."
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AJ1': {
        'text': (
            "Do crl! Vc sabe o quanto eu gosto de escrever coisas, cartas, poemas. E gosto mais ainda se vc estiver envolvida! "
            "Se quiser bater mais um papo com o Enzo robô posso te redirecionar para o início pra ti testar respostas diferentes pra ver o que eu falaria. Fico feliz que vc tenha chegado até essa etapa da conversa!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    'AJ2': {
        'text': (
            "Chatona, ta? Agr vc me ofendeu pprt. Mas n estou aqui pra dar chilique nn, pelo menos vc foi sincera agora… "
            "If u want to play a little more with it i’ll redirect u to the begining for u to test other answers, or else close this file on the browser to end the interaction. Lov u, the best!"
        ),
        'choices': [
            {'text': 'Redirecionar para conversar mais um pouco', 'next': '000'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início', 'next': 'AA'},
        ]
    },

    '000': {
        'text': "Quer explorar outros caminhos de conversa? Vou te redirecionar para o começo para você testar outras respostas.",
        'choices': [
            {'text': 'Ir para o começo', 'next': 'AA'},
            {'text': 'Fechar agora (encerrar)', 'next': 'END'},
            {'text': 'Voltar ao início (mesma coisa)', 'next': 'AA'},
        ]
    },
}

# ---------------------------
# Templates completos (cada um é um HTML independente — evita blocos duplicados)
# ---------------------------
INDEX_HTML = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>{{ title or "Enzo Simulator" }}</title>
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
      body { padding: 2rem; }
      .choice { cursor: pointer; }
      textarea { resize: vertical; }
    </style>
  </head>
  <body class="container">
    <div class="mb-4">
      <h1>{{ title }}</h1>
      {% if subtitle %}<p class="lead">{{ subtitle }}</p>{% endif %}
    </div>

    <div class="mb-3">
      <p><strong>AVISO:</strong> Este simulador não é nenhum assegurador de futuro, mas sim uma espécie de jogo que simula a mente de Enzo Daltrozo com 20 anos de idade e as respostas que daria a perguntas feitas a ele. Aproveite, moça!</p>
    </div>

    <form method="post" action="{{ url_for('start') }}">
      <div class="mb-3">
        <label for="note" class="form-label">Escreva algo (opcional)</label>
        <textarea id="note" name="note" class="form-control" rows="3" placeholder="Mensagem para o jogo..."></textarea>
      </div>

      <div class="mb-3">
        <button id="startBtn" class="btn btn-primary btn-lg">Iniciar</button>
      </div>

      <div class="mb-3">
        <small class="text-muted">Criei esse jogo/ espaço virtual especificamente pra vc. Talvez eu faça outros no futuro, mas po, muito trampo. Por enquanto só esse aqui mesmo.</small>
      </div>
    </form>
  </body>
</html>
"""

GAME_HTML = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>{{ title or "Enzo Simulator" }}</title>
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
      body { padding: 2rem; }
      .choice { cursor: pointer; }
      textarea { resize: vertical; }
    </style>
  </head>
  <body class="container">
    <div class="mb-4">
      <h1>{{ title }}</h1>
      {% if subtitle %}<p class="lead">{{ subtitle }}</p>{% endif %}
    </div>

    <div class="card p-3 mb-3">
      <h4>Pergunta</h4>
      <p style="white-space: pre-wrap;">{{ question.text }}</p>
    </div>

    <form method="post" action="{{ url_for('answer') }}">
      <input type="hidden" name="qid" value="{{ qid }}">
      <div class="d-grid gap-2">
        {% for choice in question.choices %}
          <button class="btn btn-outline-secondary" name="choice_index" value="{{ loop.index0 }}">{{ choice.text }}</button>
        {% endfor %}
      </div>
    </form>

    <div class="mt-4">
      <a href="{{ url_for('index') }}" class="btn btn-link">Voltar ao início</a>
    </div>
  </body>
</html>
"""


END_HTML = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>{{ title or "Enzo Simulator" }}</title>
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
      body { padding: 2rem; }
      .choice { cursor: pointer; }
      textarea { resize: vertical; }
    </style>
  </head>
  <body class="container">
    <div class="mb-4">
      <h1>{{ title }}</h1>
      {% if subtitle %}<p class="lead">{{ subtitle }}</p>{% endif %}
    </div>

    <div class="card p-4">
      <h4>Fim da interação</h4>
      <p>Você pode fechar esta aba/janela do navegador para encerrar a experiência.</p>
      <p>Se quiser jogar de novo, clique em "Jogar de novo".</p>
      <div class="mt-3">
        <a href="{{ url_for('index') }}" class="btn btn-primary">Jogar de novo</a>
      </div>
    </div>
  </body>
</html>
"""

# ---------------------------
# Routes
# ---------------------------
@app.route('/', methods=['GET'])
def index():
    return render_template_string(
        INDEX_HTML,
        title='Enzo Simulator',
        subtitle='YOU R MORE THAN JUST A DREAM'
    )

@app.route('/start', methods=['POST'])
def start():
    session['player_id'] = str(uuid.uuid4())
    session['note'] = request.form.get('note', '')
    return redirect(url_for('game', qid='AA'))

@app.route('/game/<qid>', methods=['GET'])
def game(qid):
    question = QUESTIONS.get(qid)
    if not question:
        return redirect(url_for('index'))
    return render_template_string(GAME_HTML, title='Enzo Simulator', subtitle=None, question=question, qid=qid)

@app.route('/answer', methods=['POST'])
def answer():
    qid = request.form.get('qid')
    try:
        choice_index = int(request.form.get('choice_index', 0))
    except Exception:
        return redirect(url_for('index'))

    question = QUESTIONS.get(qid)
    if not question:
        return redirect(url_for('index'))

    try:
        choice = question['choices'][choice_index]
    except Exception:
        return redirect(url_for('index'))

    nxt = choice.get('next')

    if isinstance(nxt, str):
        up = nxt.upper()
        if up == 'RESTART' or nxt == 'AA':
            return redirect(url_for('game', qid='AA'))
        if up == 'END':
            return redirect(url_for('end'))
        if nxt.startswith('/'):
            if nxt == '/end':
                return redirect(url_for('end'))
            return redirect(nxt)
        return redirect(url_for('game', qid=nxt))

    return redirect(url_for('index'))

@app.route('/end', methods=['GET'])
def end():
    return render_template_string(END_HTML, title='Enzo Simulator', subtitle=None)

# ---------------------------
# Run (respect PORT env var; local default 5002)
# ---------------------------
if __name__ == '__main__':
    HOST = '0.0.0.0'
    PORT = int(os.environ.get("PORT", "5008"))
    print(f"Rodando app Flask em http://127.0.0.1:{PORT}  (abrir no navegador)")
    # Mantemos debug=False e use_reloader=False para evitar conflitos com Spyder/kernel
    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)
