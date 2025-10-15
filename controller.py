from flask import Flask, render_template, request
import read_json
import verificatore
import logging
from conf_logging import setup_logging

app = Flask(__name__)

@app.route('/', methods=['GET'])
def mostra_quiz():
    logging.info("Fornisco html con la lista delle domande")
    """Ritorna html con le domande selezionate"""
    domande = read_json.read_json_quiz()
    return render_template('quiz.html', dati=domande)


@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    """Ritorna html con il risultato del quiz"""
    data = request.get_json(force=True)
    logging.info("Fornisco html con la lista delle domande")
    numero_risposte_corrette, errate = verificatore.verifica_risposte(data)
    return render_template('risultato.html', numero_risposte_corrette=numero_risposte_corrette, errate=errate)

if __name__ == '__main__':
    setup_logging()
    logger = logging.getLogger()
    logger.info("Avvio applicazione sulla porta 8080")

    app.run(debug=False, port=8080)