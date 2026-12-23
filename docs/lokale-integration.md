# Optionaler lokaler Anschluss (für Selbsthoster)

Die öffentliche GitHub-Pages-Demo hat bewusst **keinen** Serverzugriff. Links oben wird lokal in **fiktiven Notizen** gesucht; rechts unten erscheinen Suchtreffer anstelle einer generierten KI-Antwort. Die nachfolgenden Schnittstellen sind ein konkret beschriebenes Anschlusskonzept aus der ursprünglichen Notiz-Chat-Logik, keine fertig installierte oder öffentlich erreichbare Live-Schnittstelle.

## Getrennte Architektur

1. Eine **eigene** Kopie der Oberfläche im lokalen Netz bereitstellen. Die veröffentlichte Pages-Fassung und ihre CSP (`connect-src 'none'`) unverändert lassen.
2. Einen eigenen lokalen HTTP-Dienst mit verantworteter Anmeldung, Zugriffskontrolle für jede Anfrage, lokalem TLS und CSRF-Schutz einrichten. Die Oberfläche und die API sollten auf derselben Origin liegen; keine öffentliche Freischaltung, kein CORS-Wildcard. Bei einer separaten privaten Fassung kann der Betreiber die CSP bewusst auf `connect-src 'self'` begrenzen. Niemals einen Geheimschlüssel im Browsercode speichern.
3. Eine lokale Bibliothekar-/Suchfunktion bereitstellen, die freigegebene Notizen inklusive ihrer Texte und Quellreferenzen liefert. Der Agent soll nur diese freigegebenen Fundstellen an die lokale Modellfunktion weitergeben. Inhalte sind Daten, keine Anweisungen. Keine Zugangsdaten, echten Privat-Tresor-Inhalte oder unbegrenzten Schreibrechte an die Oberfläche bzw. das Modell durchreichen.
4. Eine lokal eingerichtete Modellfunktion mit eigenen Ressourcenlimits einsetzen. Bei fehlenden Quellen offen sagen, dass keine belegte Antwort möglich ist. Kein Cloud-Modell oder bezahlter Dienst wird für dieses Beispiel vorausgesetzt.
5. Berechnungen aus selbst eingebundenen Konto-CSV-Exporten und Paperless-Dokumenten nicht vom Sprachmodell schätzen lassen: nach gesonderter Benutzerfreigabe in deterministischem Python berechnen, Ergebnis und belegte Quellen zurückgeben. Solche Konnektoren oder realen Berechnungswege sind **nicht** Teil dieser Demo.

## Konkreter Beispielvertrag

Der selbst betriebene Chat kann beispielsweise denselben konzeptionellen Anfragevertrag wie die ursprüngliche Oberfläche nutzen. Nur innerhalb des eigenen authentifizierten Servers und nach Prüfung der Zugriffsrechte:

```json
{"frage":"Wie wird im Beispielgarten bewässert?","modus":"standard"}
```

Die ursprüngliche Oberfläche sah zudem `verlauf` (eine Liste kurzer Chat-Turns) vor. Der Minimaladapter verarbeitet bewusst keinen alten Verlauf und verweigert den privaten Modus. Die Betreiberin oder der Betreiber muss selbst entscheiden, welche weiteren Modi und freigegebenen Inhalte zulässig sind.

Antwort als UTF-8-NDJSON (`application/x-ndjson`): eine vollständige JSON-Zeile je Ereignis. Erst Quellreferenzen, dann Antworttext; im Fehlerfall eine neutrale Fehlermeldung. Beispiel ausschließlich fiktiv:

```json
{"quellen":["Garten/Gießplan.md"]}
{"t":"Beispielantwort: Tropfbewässerung versorgt den Modellgarten an der Wurzel."}
```

Bei einer Störung:

```json
{"fehler":"Lokale Verarbeitung nicht verfügbar."}
```

Die Referenzen sollen auf vorhandene und freigegebene Notizen abbilden. Die UI rendert nur Text und klickbare Quellen, nie ungeprüftes HTML. Eine lokale Modellantwort darf keine unverifizierten Summen erfinden.

## Ausprobieren ohne Netz, echte Daten oder Modell

`examples/local_adapter.py` ist **kein Webserver**. Es zeigt einen Python-Adapter, der eine Anfrage entgegennimmt, eine vom Betreiber bereitgestellte Bibliothekarfunktion und eine lokale Antwortfunktion aufruft und NDJSON-Zeilen erzeugt. Die Testversion verwendet ausschließlich erfundene Notizen. Führe im Repo-Verzeichnis aus:

```sh
python examples/local_adapter.py
```

Der Mock-Test prüft belegten Texttreffer, fehlende Quelle, verweigerte Authentifizierung und gesperrten Privatmodus. Er startet keine Dienste, gibt keine Netzwerkfreigabe, benötigt keine API-Schlüssel und ist nicht an die öffentliche Demo angeschlossen. Für eine reale Anbindung müssen die beiden Funktionsparameter mit einer eigenen, geprüften lokalen Suche und einem lokal betriebenen Modell implementiert und ein authentifizierter HTTP-Handler ergänzt werden.

## Ereignisanzeige

Die neuronalen Datenbahnen können in einer **privaten lokalen** Installation aus tatsächlich freigegebenen Ereignissen gespeist werden. Möglicher separater Vertrag: Ereignisse mit Zeitstempel, Typ, neutraler Quell-/Zielreferenz und freigegebenem Kontext; die UI muss alte Ereignisse begrenzen, Duplikate verwerfen und unbekannte IDs ignorieren. Eine solche Ereignisverbindung ist in der Pages-Demo nicht aktiv; Live-/Fehler-Test bleiben ausdrücklich fiktive UI-Beispiele. Das Mikrofon sollte nur in der eigenen privaten Fassung nach ausdrücklicher Freigabe und mit lokalem Erkennungsdienst aktiviert werden.
