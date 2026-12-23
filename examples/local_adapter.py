"""Optionales, lokales Integrationsbeispiel. KEIN HTTP-Server; kein Netzwerkzugriff.
Die Standardinstanz der GitHub-Pages-Demo lädt diese Datei nicht.
Ein Selbsthoster kann die Funktion in einen eigenen authentifizierten
Same-Origin-HTTP-Handler einbinden und eine eigene lokale Bibliothekar-
Funktion injizieren. Dieses Modul verwendet ausschließlich einen Mock im Test.
"""
import json
from typing import Callable, Iterable, Mapping, Iterator

VALID_MODES = {"standard", "recht", "pflege"}
MAX_QUERY = 1000

def ndjson(obj: Mapping) -> str:
    return json.dumps(dict(obj), ensure_ascii=False) + "\n"

def chat_ndjson(payload: Mapping, *, authorized: bool,
                librarian: Callable[[str, str], Iterable[Mapping]],
                answer_local: Callable[[str, list[dict], str], str]) -> Iterator[str]:
    """Nur nach Authentifizierung/ACL-Prüfung aufrufen.
    librarian liefert ausschließlich freigegebene, lokal gefundene Quellen;
    answer_local bleibt lokal und darf keine Tools eigenmächtig ausführen.
    """
    if not authorized:
        yield ndjson({"fehler": "Nicht autorisiert."})
        return
    q, mode = payload.get("frage"), payload.get("modus", "standard")
    if not isinstance(q, str) or not q.strip() or len(q) > MAX_QUERY or mode not in VALID_MODES:
        yield ndjson({"fehler": "Ungültige Anfrage oder nicht freigegebener Modus."})
        return
    try:
        # Keine private Eingabe oder unbekannten Modi verarbeiten.
        sources = []
        for hit in librarian(q.strip(), mode):
            ref, text = hit.get("ref"), hit.get("text")
            if isinstance(ref, str) and ref and isinstance(text, str) and text:
                sources.append({"ref": ref, "text": text})
            if len(sources) >= 8:
                break
        yield ndjson({"quellen": [s["ref"] for s in sources]})
        if not sources:
            yield ndjson({"t": "Keine freigegebene Quelle gefunden."})
            return
        answer = answer_local(q.strip(), sources, mode)
        if not isinstance(answer, str) or not answer.strip():
            yield ndjson({"fehler": "Keine lokale Antwort verfügbar."})
            return
        yield ndjson({"t": answer})
    except Exception:
        # Keine Ausnahme, Geräteadresse, Dateipfade oder Zugangsinformation ausgeben.
        yield ndjson({"fehler": "Lokale Verarbeitung nicht verfügbar."})

if __name__ == "__main__":
    touched = []
    def mock_librarian(q, mode):
        touched.append(q)
        if "tropf" in q.lower():
            return [{"ref": "Garten/Gießplan.md", "text": "Fiktive Tropfbewässerung."}]
        return []
    def mock_answer(q, sources, mode):
        return "Beispielantwort aus freigegebener Quelle: " + sources[0]["text"]
    def collect(q, authorized=True, mode="standard"):
        return [json.loads(x) for x in chat_ndjson({"frage": q, "modus": mode}, authorized=authorized,
                                                  librarian=mock_librarian, answer_local=mock_answer)]
    assert collect("Tropfbewässerung")[0] == {"quellen": ["Garten/Gießplan.md"]}
    assert "Fiktive Tropfbewässerung" in collect("Tropfbewässerung")[1]["t"]
    assert collect("unbekannt")[0] == {"quellen": []}
    assert "Keine" in collect("unbekannt")[1]["t"]
    prior = len(touched)
    assert "fehler" in collect("Tropfbewässerung", False)[0]
    assert "fehler" in collect("Tropfbewässerung", True, "privat")[0]
    assert len(touched) == prior
    print("Mock-Tests bestanden; kein Netz, keine echten Daten.")
