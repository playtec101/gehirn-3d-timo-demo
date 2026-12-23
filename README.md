# Timos 3D-Gehirn – fiktive Demo

**[Interaktive öffentliche Demo öffnen](https://playtec101.github.io/gehirn-3d-timo-demo/)**

Danke an Timo für die ursprüngliche Darstellung und die Idee! Timos Original-Renderer bleibt visuell unverändert; diese öffentliche Fassung enthält ausschließlich fiktive Daten: 39 Beispielnotizen, 63 Verknüpfungen, 8 Regionen.

## Bedienung

Ziehen zum Drehen, Mausrad zum Zoomen, Notizen suchen oder anklicken. Oben: Gesamtansicht, Rundflug, Live-Test, Fehler-Test, Solo-Gehirn. Live- und Fehler-Test zeigen nur fiktive, ausdrücklich ausgelöste Ereignisse.

- Links oben: **Volltextsuche** über Titel, Pfad, Bereich und vollständigen fiktiven Notiztext. Texttreffer sind gekennzeichnet; ein Klick öffnet die Notiz samt Beispieltext. Probiere zum Beispiel `Tropfbewässerung`, ein Begriff, der nur im Text der Notiz „Gießplan“ vorkommt.
- Rechts unten: **Notiz-Chat** zeigt lokale Trefferlisten mit klickbaren Quellen, keine generierte KI-Antwort. Er benötigt keine KI-API, kein Konto und kein Backend. Mikrofon, Tresor sowie Server-Telemetrie sind in dieser öffentlichen Version deaktiviert.
- Die Demo enthält keinen Zugang zu privaten Notizen, echten Ereignissen, Konto-CSV-Exporten, Paperless oder einem NAS.

## Optional: eigene lokale Installation

Wer tatsächlich mit einer selbst gehosteten lokalen KI und einem freigegebenen Bibliothekar arbeiten möchte, findet [hier eine konkrete Schnittstellenbeschreibung](docs/lokale-integration.md) und ein [getrenntes, eigenständig geschriebenes Python-Beispiel](examples/local_adapter.py) mit fiktivem Mock-Test. Diese Datei wird von der GitHub-Pages-Demo **nicht** geladen oder ausgeführt. Eine tatsächliche Modell-/Bibliothekar-Anbindung erfordert den eigenen lokalen, abgesicherten Dienst und ist nicht Bestandteil der öffentlichen Demo.

Renderer: Timo; diese Veröffentlichung ist eine statische Demo, keine allgemeine Open-Source-Lizenz für den Renderer. Die MIT-Lizenz in THIRD-PARTY-NOTICES.txt gilt nur für Three.js r147 und die zugehörigen lokalen Effekte unter libs/. Kein Builder, keine private Datenquelle und kein Beispiel-Vault-Archiv veröffentlicht.

Die Content Security Policy unterbindet Netzwerkverbindungen aus dem Renderer; nur lokal bereitgestellte JavaScript-Bibliotheken werden geladen.
