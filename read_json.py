import json
import logging
import random

logger = logging.getLogger()

def shuffle_opzioni_risposta(domanda):
    # trasforma le opzioni da lettere a numeri, in modo randomico. Quindi la lettere N viene mappata con un numero
    # inoltre, tengo traccia del numero associato alla risposta corretta che è sempre la lettera "a".
    # serve per fare in modo che le domande non siano visualizzate sempre con lo stesso ordine.
    domanda_elaborata = {"domanda": domanda["domanda"]}
    # opzioni contiene una lista di lettere ["a", "b", "c", .....]
    opzioni = [i for i in domanda.keys() if i.lower().strip() != "domanda"]
    # mischio le opzioni in modo random, diventa ad esempio ["b", "a", "c"] -> la "A" non è sempre la prima
    random.shuffle(opzioni)
    # converto le lettere in numeri e aggiunto la chiave "corretta" per ricordarmi quale numero corrisponde alla "a"
    for index, opzione in enumerate(opzioni):
        domanda_elaborata[index] = domanda[opzione]
        if opzione.lower() == "a":
            domanda_elaborata["corretta"] = index

    return domanda_elaborata


def read_json_quiz():
    quiz = []
    logger.info("Leggo il JSON con le domande e le seleziono")
    with open("batteria.quiz.01.json", encoding="utf8") as json_file:
        # leggo il json
        json_data = json.load(json_file)
        # per ogni "materia" estraggo la materia e per ora le prime N domande
        for i in json_data:
            materia = i["materia"]
            numero_domande = i["numero"]
            domande = i["domande"]
            # mischio in modo random le domande
            random.shuffle(domande)
            # seleziono, dopo averle mischiate, le prime N domande dove N è "numero_domande"
            logger.debug(f"Seleziono {numero_domande} domande per la materia {materia}")
            domande_selezionate = domande[0:numero_domande]
            # processo le domande per mischiare le lettere: altrimenti la risposta "A" sarebbe sempre corretta
            domande_elaborate = []
            logger.debug("Mischio le risposte in modo randomico")
            for d in domande_selezionate:
                domande_elaborate.append(shuffle_opzioni_risposta(d))

            quiz.append({
                "materia": materia,
                "domande": domande_elaborate
            })
        return quiz


