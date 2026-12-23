import brain


def test_citare_la_testata_non_e_un_dettaglio_inventato():
    assert brain.e_solo_testata("Lo riportano Moto.it.")
    assert brain.e_solo_testata("Lo riporta la testata Stellantis News.")
    assert brain.e_solo_testata("Scrive Quattroruote")


def test_un_fatto_resta_un_dettaglio_inventato():
    assert not brain.e_solo_testata("La comparazione ha acceso discussioni.")
    assert not brain.e_solo_testata("Lo riporta Moto.it, che parla di 300 cavalli e un prezzo di 90.000 euro")
    assert not brain.e_solo_testata("sorprende gli investitori")


def test_senza_riformulazioni_toglie_solo_la_testata():
    tenuti = brain.senza_riformulazioni(
        ["Lo riportano Moto.it.", "La comparazione ha acceso discussioni."],
        "MotoGP: nuovi orari per tutti")
    assert tenuti == ["La comparazione ha acceso discussioni."]
