"""Il link affiliato sullo stesso argomento del video (link_pertinenti.py)."""
import link_pertinenti as lp


def test_motori_dashcam():
    riga = lp.riga_pertinente({"titolo": "La dashcam ti salva dalla multa"},
                              "it", "di motori")
    assert riga.startswith("Dashcam per l'auto su Amazon (link affiliato): ")
    assert "k=dashcam+auto" in riga and "tag=davidedurazzi-21" in riga


def test_motori_vince_il_piu_specifico():
    riga = lp.riga_pertinente(
        {"titolo": "Gomme invernali: catene obbligatorie dal 15 novembre"},
        "it", "di motori")
    assert riga.startswith("Catene e calze da neve")


def test_motori_argomento_non_capito_niente_link():
    assert lp.riga_pertinente({"titolo": "Il nuovo logo del marchio"},
                              "it", "di motori") == ""


def test_gaming_usa_il_gioco():
    riga = lp.riga_pertinente({"titolo": "GTA 6: nuovo trailer"}, "it",
                              "gaming", gioco="GTA 6")
    assert riga == ("GTA 6 su Amazon (link affiliato): "
                    "https://www.amazon.it/s?k=GTA+6&tag=davidedurazzi-21")


def test_gaming_senza_gioco_niente_link():
    assert lp.riga_pertinente({"titolo": "Le console costano di piu'"},
                              "it", "gaming", gioco="") == ""


def test_inglese_niente_link_amazon_it():
    assert lp.riga_pertinente({"titolo": "Dashcam saves you"}, "en",
                              "di motori") == ""
