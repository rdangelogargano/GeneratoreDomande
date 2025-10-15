import logging
logger = logging.getLogger()

def verifica_risposte(risposte):
    logger.info("Calcolo il numero delle risposte corrette ed estraggo quelle sbagliate")
    errate = []
    numero_risposte_corrette = 0
    for risposta in risposte:
        selected = risposta["selected_index"]
        corretta = risposta["corretta"]
        if selected == corretta:
            numero_risposte_corrette = numero_risposte_corrette + 1
        else:
            errate.append({
                "materia": risposta["materia"],
                "domanda": risposta["domanda"]
            })
    return numero_risposte_corrette, errate