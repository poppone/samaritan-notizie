"""Il link affiliato che parla dello stesso argomento del video.

Le righe fisse di config.link_descrizione() sono uguali su ogni video
("accessori per l'auto", "giochi scontati"): chi legge la descrizione di un
video sulle dashcam clicca molto piu' volentieri su "la dashcam su Amazon"
che su un link generico. Questa riga va SOPRA quelle fisse.

Regole:
- solo per i video in italiano: il tag davidedurazzi-21 e' di amazon.it, e
  chi guarda in inglese non compra li';
- sempre la dicitura "link affiliato" (regola Amazon e di Davide);
- nessun link se non si capisce l'argomento: meglio niente che un link a
  caso. Restano comunque le righe fisse.

Il file e' identico in samaritan_v2 e samaritan-notizie: se lo cambi in uno,
copialo nell'altro.
"""

import re
from urllib.parse import quote_plus

TAG_AMAZON = "davidedurazzi-21"

# Parola (o radice) che si cerca nel testo del video -> (cosa scrivere, cosa
# cercare su Amazon). In ordine: vince la prima che compare, quindi le piu'
# specifiche stanno in alto.
ARGOMENTI_MOTORI = [
    (r"dash ?cam|telecamera per auto", "Dashcam per l'auto", "dashcam auto"),
    (r"catene|neve|ghiaccio", "Catene e calze da neve", "catene neve auto"),
    (r"pressione|gonfi|compressore", "Compressore portatile per le gomme",
     "compressore portatile auto"),
    (r"gomm|pneumatic|invernal|quattro stagioni|4 stagioni",
     "Accessori per le gomme (manometro, compressore)",
     "manometro pressione pneumatici"),
    (r"colonnin|ricaric|wallbox|elettric|plug.?in|ibrid",
     "Cavi e accessori per la ricarica dell'auto elettrica",
     "cavo ricarica auto elettrica tipo 2"),
    (r"batteri|avviament|booster", "Avviatore portatile per la batteria",
     "avviatore batteria auto portatile"),
    (r"carplay|android auto|navigator|infotainment",
     "Adattatore CarPlay / Android Auto wireless",
     "adattatore carplay wireless"),
    (r"olio motore|tagliando|filtro", "Olio e kit per il tagliando",
     "olio motore"),
    (r"lavaggio|pulizi|lucid|cera", "Kit per pulire l'auto",
     "kit pulizia auto"),
    (r"seggiolin|bambin", "Seggiolini auto per bambini", "seggiolino auto"),
    (r"benzin|diesel|gasolio|carburant|pieno|consum",
     "Accessori per risparmiare in auto", "accessori auto risparmio"),
]


# Argomenti per cui Davide ha un'affiliazione diretta che paga di piu'
# di Amazon: etichetta di ARGOMENTI_MOTORI -> (nome negozio, link).
LINK_DIRETTI = {
    "Dashcam per l'auto": ("GKU", "https://xtutradinglimited.pxf.io/MKrErY"),
}


def _amazon(cerca):
    return f"https://www.amazon.it/s?k={quote_plus(cerca)}&tag={TAG_AMAZON}"


def _testo(dati):
    pezzi = [dati.get(k) or "" for k in
             ("titolo", "descrizione", "testo", "script", "query_video")]
    return " ".join(str(p) for p in pezzi).lower()


def riga_motori(dati):
    testo = _testo(dati)
    if not testo.strip():
        return ""
    for schema, etichetta, cerca in ARGOMENTI_MOTORI:
        if re.search(schema, testo):
            if etichetta in LINK_DIRETTI:
                dove, url = LINK_DIRETTI[etichetta]
                return f"{etichetta} su {dove} (link affiliato): {url}"
            return f"{etichetta} su Amazon (link affiliato): {_amazon(cerca)}"
    return ""


def riga_gaming(gioco):
    """gioco: il nome gia' pulito (brain._pulisci_nome_gioco), o vuoto."""
    gioco = (gioco or "").strip()
    if not gioco:
        return ""
    return f"{gioco} su Amazon (link affiliato): {_amazon(gioco)}"


def riga_pertinente(dati, lingua, argomento, gioco=""):
    """La riga da mettere sopra i link fissi, o "" se non serve."""
    if (lingua or "it").lower() != "it" or not dati:
        return ""
    argomento = (argomento or "").strip().lower()
    if "motori" in argomento:
        return riga_motori(dati)
    if "gaming" in argomento or "videogioc" in argomento:
        return riga_gaming(gioco)
    return ""
