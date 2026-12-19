"""Il feed di Google News si riprova dopo un 5xx o un errore di rete."""
import os

os.environ.setdefault("GROQ_API_KEY", "x")
os.environ.setdefault("PEXELS_API_KEY", "x")

import pytest
import requests

import brain


class Risposta:
    def __init__(self, codice):
        self.status_code = codice
        self.content = b"<rss><channel></channel></rss>"

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code))


@pytest.fixture(autouse=True)
def senza_attese(monkeypatch):
    monkeypatch.setattr(brain.time, "sleep", lambda s: None)


def test_un_503_poi_ok(monkeypatch):
    codici = iter([503, 200])
    monkeypatch.setattr(brain.requests, "get",
                        lambda url, timeout: Risposta(next(codici)))
    assert brain._scarica_rss("u").status_code == 200


def test_sempre_503_alza(monkeypatch):
    chiamate = []
    def finto(url, timeout):
        chiamate.append(1)
        return Risposta(503)
    monkeypatch.setattr(brain.requests, "get", finto)
    with pytest.raises(requests.HTTPError):
        brain._scarica_rss("u")
    assert len(chiamate) == len(brain.ATTESE_RIPROVA_RSS) + 1


def test_un_404_non_si_riprova(monkeypatch):
    chiamate = []
    def finto(url, timeout):
        chiamate.append(1)
        return Risposta(404)
    monkeypatch.setattr(brain.requests, "get", finto)
    with pytest.raises(requests.HTTPError):
        brain._scarica_rss("u")
    assert len(chiamate) == 1


def test_timeout_poi_ok(monkeypatch):
    esiti = iter([requests.Timeout(), Risposta(200)])
    def finto(url, timeout):
        e = next(esiti)
        if isinstance(e, Exception):
            raise e
        return e
    monkeypatch.setattr(brain.requests, "get", finto)
    assert brain._scarica_rss("u").status_code == 200
