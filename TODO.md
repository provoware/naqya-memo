<!-- NAQYA_RELEASE_STATE:START -->
# 🚦 NAQYA · KANONISCHER RELEASE-STAND

> **Version:** 0.12.2.3-UI-SIMPLIFICATION-INPUT-GUIDANCE  
> **Feature Freeze:** 🔒 AKTIV  
> **Reale Release-Gates:** **1/7 PASS**  
> **Release:** 🔴 NO-GO  
> **Wahrheitsquelle:** registry/VERSION.json + registry/PROJECT_STATUS.json + reale Gate-Evidence

| Gate | Prüfung | Zustand |
|---|---|---|
| GATE_01_8H_SOAK | 8-Stunden-Dauertest | 🟡 PRECHECK_PASS |
| GATE_02_CHROMIUM | Chromium reale Browser-Abnahme | 🟡 BLOCKED |
| GATE_03_FIREFOX | Firefox reale Browser-Abnahme | 🟡 BLOCKED |
| GATE_04_LINUX_MICROPHONE | Linux reales Mikrofon | 🟡 BLOCKED |
| GATE_05_STORAGE_FAILURE | Linux Speicherfehler/Recovery | 🟢 PASS |
| GATE_06_ANDROID_DEVICE | Android APK + echtes Gerät | 🟡 BLOCKED |
| GATE_07_IOS_IPHONE_X | iPhone X / iOS 16.7.16 | 🟡 BLOCKED |

**Regel:** Automatische Tests, Simulationen und Quellcode-Prüfungen ersetzen keine reale Evidence.

**Nächster erlaubter Schritt:** Nach grünem automatischem Konsolidierungs-Gate ausschließlich reale Release-Gates schließen: Gate 01 8h-Soak, danach Gates 02-04 auf realem Linux, anschließend Gates 06-07 auf echten Mobilgeräten.
<!-- NAQYA_RELEASE_STATE:END -->

## Gate 06 · Artefakt-Attestierung 29.12.2026
- [x] P0 · APK-SHA-256, gültige getrennte Zertifikate, Paket/Version/Debugflag vor Geräte-Mutation prüfen; installierte base.apk mit Prüfsumme abgleichen, PID validieren. Synthetische Negativfälle und vollständiger simulierter Ablauf geprüft.
- [x] P0 · Kanonischer Evidence-Contract weist alte/unvollständige PASS-Dateien ab; Preflight verlangt SDK-Werkzeuge im PATH. 24 Android-, 26 Evidence- und 3 Preflight-Tests lokal PASS.
- [ ] P0 · CI am endgültigen HEAD; echte signierte Artefakte, isoliertes physisches Android-Gerät und getrennte iOS-/Linux-Gates nach bestehender Reihenfolge. Keine Freigabe aus Simulation oder Signatur ohne Publisher-Vertrauensnachweis.



## 🔐 Android Gate 06 – Installationsrückmeldung (02.11.2026)

- [x] 2026-11-02 | P0 · Gate 06 | Bei Debug- und signierter Release-APK eine abschließende ADB-`Success`-Zeile zusätzlich zu Exitcode 0 verlangen (PR #140) | prüfen: zwei synthetische Negativtests mit `Failure` trotz Exitcode 0, keine nachfolgende Paketabfrage | fertig wenn: `BLOCKED` mit Fehlerklasse und Schritt statt falschem PASS; reale Android-Abnahme separat offen.

## 🔐 Android Gate 06 – Debug-Paketabfrage (02.11.2026)

- [x] 2026-11-02 | P0 · Gate 06 | Fehlerhafte `adb shell dumpsys package`-Abfrage bei Debug-Abnahme trotz plausibler Versionsausgabe blockieren (PR #140) | prüfen: synthetischer Negativtest `acceptance_dumpsys_error`, Quality-CI auf PR-HEAD | fertig wenn: `BLOCKED` und `ACCEPTANCE_METADATA_QUERY_FAILED`, keine Logcat- oder Release-Abnahme; reale Hardwareprüfung bleibt offen.

## 🔐 Android Gate 06 – signierte Release-Nachweise (02.11.2026)

- [x] 2026-11-02 | P0 · Gate 06 | ADB-Fehler bei Release-Paketabfrage und Prozessprüfung trotz plausibler Teil-Ausgabe blockieren (PR #140) | prüfen: zwei synthetische Negativfälle `release_dumpsys_error`/`release_pidof_error`, GitHub Quality am finalen PR-HEAD | fertig wenn: `BLOCKED` mit Fehlerklasse und Schritt, keine falsche Freigabe; reale Geräteabnahme bleibt offen.
- [ ] 2026-11-02 | Gate 06 · echte Abnahme | Debug- und signierte Release-APK auf physischem Android-Gerät vollständig prüfen | prüfen: echte ADB-/Geräte-Evidence und kanonischer Evaluator | fertig wenn: reale Gate-Evidence PASS; Simulationen zählen nicht.

## 🔐 Android-Gate 06 · ADB-Zeitüberschreitungen (02.11.2026)

- [x] 2026-11-02 | P0 · Gate 06 | Logcat-Lesefehler mit scheinbarer PASS-Ausgabe in Start- und Persistenzphase sicher blockieren (PR #140) | geprüft: zwei synthetische Negativtests + GitHub Quality auf Quell-HEAD `2f939501` PASS (41454237043); finalen Dokumentations-HEAD erneut prüfen | fertig wenn beide Phasen `LOGCAT_READ_FAILED` schreiben, die Release-Installation unterbleibt und echte Geräteabnahme separat offen bleibt.


- [x] 2026-11-02 | P0 · Gate 06 | Debug-APK vor signiertem Release-Test zwingend erfolgreich deinstallieren (PR #140) | prüfen: ADB-Fehlercode und Exitcode 0 mit `Failure` führen zu `BLOCKED`, kein Release-Installationsaufruf; GitHub Quality am endgültigen Commit prüfen | fertig wenn: beide synthetischen Negativfälle bestehen; reale Android-Abnahme bleibt gesondert offen.

- [x] 2026-11-02 | P0 · Gate 06 | Leere, ungültige oder fehlerhaft gelesene SDK-Version vor APK-Installation als BLOCKED abweisen (PR #140) | geprüft: drei Negativfälle, kein Installationsaufruf, Quality-CI auf Patch-Commit PASS (41407190034); finalen Dokumentations-HEAD erneut prüfen | Quellschutz nachgewiesen, reale Android-Abnahme bleibt separat.

- [x] 2026-11-02 | P0 · Gate 06 | ADB-Timeout und Betriebssystemfehler bei Gerätebefehlen fail-closed als BLOCKED dokumentieren | prüfen: drei neue isolierte Negativtests (Installations-Timeout, Geräteabfrage-Fehler, zweiter Logcat-Timeout) plus Quality-CI (PR #140: PASS) | fertig wenn: Ausnahme nicht unkontrolliert ausbricht und keine alte PASS-Evidence wiederverwendet wird.
- [ ] 2026-11-02 | P0 · Gate 06 | Auf echtem Android-Gerät mit Debug- und signierter Release-APK prüfen | prüfen: echte Audio-, Erinnerungs- und Persistenznachweise; kanonischer Evaluator | fertig wenn: Gate 06 real PASS und Gesamtfreigabe unabhängig erneut geprüft.



## 🔐 NI-20261102-03 · Sechs reale Release-Gates – technischer Abnahmeplan

- [x] 2026-11-02 | P0 · Gate-Sicherheit | Vorprüfung von realem Hardwarelauf trennen und gegen Daten-/Evidence-Mutation absichern | prüfen: `test_readonly_preflight.py`, GitHub-CI am endgültigen Commit | fertig wenn: ausschließlich 6 Gates auf Voraussetzungen geprüft werden und Nachweisdateien unverändert bleiben.
- [ ] 2026-11-02 | P0 · Gate 01 | Ungestörten echten 8-Stunden-Lauf auf geeignetem Linux-System durchführen | prüfen: monotone Laufzeit ≥ 28.800 s, echte Integrität und Checkpoints, kein künstlicher PASS | fertig wenn: kanonisches Gate 01 real PASS mit überprüfbarer Abschluss-Evidence.
- [ ] 2026-11-02 | P0 · Gates 02/03 | Chromium und Firefox mit realem Memo-/Tastatur-/Barrierefreiheits-/Recovery-Test auf Linux ausführen | prüfen: echte Browsersitzungen und Laufzeitbelege; Screenshot oder Versionsabfrage allein nicht PASS | fertig wenn: beide Gate-Verträge unabhängig vollständig belegt und kanonisch PASS.
- [ ] 2026-11-02 | P0 · Gate 04 | Physisches Linux-Mikrofon mit FFmpeg aufnehmen und Asset-Integrität nachweisen | prüfen: reale Audioaufnahme ≥ 2 s, Hash, Bytes, Device-Zugang, Negativfall | fertig wenn: Gate 04 PASS mit realer Geräte-Evidence.
- [ ] 2026-11-02 | P0 · Gate 06 | Android Debug- und signierte Release-APK an genau einem echten Gerät prüfen | prüfen: Mikrofon, Erinnerungen, Datenerhalt nach Neustart, signierter Release-Start | fertig wenn: Gate 06 PASS und Device-Evidence vollständig.
- [ ] 2026-11-02 | P0 · Gate 07 | Signierte iOS-App am realen iPhone X mit erforderlicher iOS-Version prüfen | prüfen: Audio, Erinnerung, Integrity, Persistenz und Neustart über macOS/Xcode | fertig wenn: Gate 07 PASS und Device-Evidence vollständig.
- [ ] 2026-11-02 | P0 · technische Schlussprüfung | Sieben Gates gemeinsam und erneut auf finalem main prüfen, Status/README/TODO synchronisieren | prüfen: kanonischer Evaluator, CI, Quell- und Geräte-Evidence, keine Freeze-Lockerung | fertig wenn: 7/7 real PASS und Freigabekriterien beweisbar erfüllt.
- [ ] 2026-11-02 | P0 · Nutzer-Endabnahme | **Ausschließlich allerletzter Projektschritt, niemals vorgezogen** | prüfen: technische Schlussprüfung vollständig bestanden, keine ausstehenden Pflichtaufgaben | fertig wenn: Nutzer nach der vollständig abgeschlossenen Technik selbst abgenommen hat.


### NAQYA Sicherheitsänderung aus PR #137

- [ ] 02.11.2026 | Release-Evidence | Elternordner-Symlinks fail-closed ablehnen (separater konsolidierte Integration) | prüfen: zwei Negativtests + GitHub-Quality auf PR-HEAD | fertig wenn: CI grün, fachlich geprüft und separat integriert; reale Gates weiterhin gesondert abzunehmen.

### NAQYA Sicherheitsänderung aus PR #135

- [ ] 2026-11-02 | NI-20261102-02 · Zeitlimit | Fehlende technische Timeout-/Stillstandsicherung in Browser-/Native-/Backup-/Gerätetestpfaden nachführen | prüfen: individuelle Zeitbudgets, 8-h-Soak-Ausnahme, Original-/Statusschutz, Fehlereinstufung, Negativtests | fertig wenn: auch technische Wächter belegt; dokumentierte Regel ist noch kein Runtime-PASS.

### NAQYA Sicherheitsänderung aus PR #133

- [ ] 2026-11-01 | Release Gate 07 | Entwurfs-PR: Konsolen-PASS ohne Audio-/Persistenz-Nachweise blockieren | `test_ios_launch_timeout_gate.py` und `test_ios_termination_gate.py` + Quality-CI prüfen | fertig wenn CI auf PR-HEAD grün und echte iPhone-X-Abnahme separat nachgewiesen (NO-GO bis dahin)

### Android-Gate 06: PASS-Evidence strukturell absichern (01.11.2026)
- [ ] 2026-11-01 | Release-Gate 06 | Nur vollstaendige Debug-/Release-Geraetenachweise als PASS akzeptieren | pruefen: nacktes PASS, fehlende und widerspruechliche Felder werden INVALID_EVIDENCE; synthetischer vollstaendiger Fall bleibt PASS; GitHub-CI | fertig wenn: PR validiert, reale Android-Abnahme separat nachgewiesen und weiterhin keine automatische Freigabe erfolgt.

### NAQYA Sicherheitsänderung aus PR #131

- [ ] 2026-11-01 | Gate 04 · Evidenz | Vollständige Aufnahmemetadaten bei `PASS` erzwingen (konsolidierte Integration) | prüfen: sechs synthetische Negativ-/Positivtests, GitHub-Quality-CI, echte Mikrofonabnahme getrennt | fertig wenn: Quellprüfung auf PR-HEAD grün und reale Gate-Evidence später unabhängig erbracht ist.

### NAQYA Sicherheitsänderung aus PR #130

- [ ] 2026-11-01 | Gate 05 · P0 | Unvollständige Speicherfehler-PASS-Nachweise im Evaluator zurückweisen | prüfen: Negativtests für fehlende Proben, falsche Fehlernummer und fehlende Recovery-Matrix; CI auf PR-HEAD | fertig wenn: nur vollständige Struktur PASS ergibt und kanonischer Release-Stand 1/7 NO-GO bleibt.


### 🔐 Firefox-Gate 03: veraltete PASS-Evidence bei neuem Prüflauf sperren · 01.11.2026

Der Firefox-Prüfer setzt die kanonische Gate-Datei **vor der Programmerkennung und Versionsabfrage** auf `BLOCKED`. Ein Abbruch kann dadurch keinen früheren `PASS` als neuen Prüfnachweis stehen lassen. Drei isolierte Regressionstests prüfen Unterbrechungen und fehlendes Firefox. **Keine reale Firefox-Endabnahme; 1/7 reale Gates, NO-GO.** Änderung als isolierter Konfliktaufgelöste Integration.




## 🔐 Chromium-Gate 02 · echte Browser-Endabnahme (01.11.2026)

- [ ] 2026-11-01 | P0 · Gate 02 | Bildschirmfoto nur als Vorprüfung zählen, nicht als Browser-Endabnahme | prüfen: drei isolierte Chromium-Regressionstests und GitHub-Qualitätsprüfung; danach echte Memo-, Tastatur-, Barrierefreiheits- und Wiederherstellungsabläufe im Browser | fertig wenn: echte Browser-Endabnahme unabhängig belegt und Gate 02 erst danach PASS meldet.



## Speicher-Gate 05 · Wiederanlauf-Sicherheit (01.11.2026)

- [ ] 2026-11-01 | P0 · Gate 05 | Frühabbruch eines neuen Speicherfehlertests darf keinen alten PASS erhalten | prüfen: 2 Abbruch-Regressionen und 3 bestehende Speicherfehler-Tests im Qualitätsworkflow, anschließend realer Linux-Prüflauf | fertig wenn: CI am PR-HEAD grün und reale Gate-Evidence unabhängig neu erzeugt ist.

## 🔐 Sicherheitsintegration – prüfbare Aufgaben vom 01.11.2026

- [ ] 2026-11-01 | P0 · Gate-Schutz | Vier bereits isoliert geprüfte Quellenkorrekturen #121–#124 auf demselben Stand integrieren | prüfen: 14 Schutzregressionen (Android 7, Dauerlauf 2, Chromium 3, Mikrofon 2); unveränderte Release-Gates | fertig wenn: gemeinsame CI auf aktuellem Integrations-HEAD grün und kein alter PASS wiederverwendbar.
- [ ] 2026-11-01 | P0 · Herkunft | [Versionsherkunft #110](https://github.com/provoware/naqya-memo/issues/110) getrennt aufklären | prüfen: historischen Donor-/Freeze-Zweig mit Herkunftsnachweis abgleichen; nicht ungeprüft mitmischen | fertig wenn: fremde Quellherkunft lückenlos belegt.
- [ ] 2026-11-01 | P0 · Freigabe | Echte, bislang blockierte Hardware-/Browser-Gates weiterhin getrennt nachweisen | prüfen: tatsächlicher 8-Stunden-Test, Desktop-Browser und Mikrofon, Android/iOS-Geräte | fertig wenn: kanonischer Evaluator alle sieben Prüfungen PASS meldet; bis dahin NO-GO.


### 🔐 Android-Gate: alte PASS-Evidence bei neuem Prüflauf entwerten · 31.10.2026
Der Android-Geräteprüfer setzt den Nachweis **vor dem ersten ADB-Aufruf** auf `BLOCKED`. Auch ein Abbruch, eine Zeitüberschreitung oder ein fehlerhafter Geräteabruf darf keinen alten PASS-Nachweis stehen lassen. Drei simulierte Regressionstests sind in der Qualitätsprüfung eingebunden; **keine echte Android-Geräteabnahme**, weiterhin **1/7 reale Gates · NO-GO**. Änderung nur als isolierter PR-Entwurf.


### 🔐 Release-Evidence-Identität · 25.10.2026 (PR-Prüfung ausstehend)
Der Release-Evaluator und die Statuskonsolidierung verwenden nun ausschließlich exakt benannte Gate-Dateien, prüfen Gate-Identität/JSON-Typ und verwerfen als PASS umetikettierte Kurztests. Ungültige oder verknüpfte Evidence bleibt `INVALID_EVIDENCE` statt GO. Synthetische Regressionstests prüfen nur diese Schutzlogik, **keine** reale Hardware. Die kanonischen realen Gates bleiben **1/7 PASS · NO-GO**; Die erste GitHub-CI nach Importkorrektur bestand auf Code-HEAD `25aef6bb` (Lauf `40148667614`); die abschließende Dokumentations-/Grenzfallergänzung wird erneut geprüft.

### 📋 Release-Pflichtmatrix · Stand 25.10.2026 (nur belegte Zustände)

| Pflichtbereich | Evidenz / Ist | Offene Prüfung | Zustand |
|---|---|---|---|
| Fachfunktionen und Grenzfälle | Historische Domain-/Service-Tests in `core/reference_python/tests/` | Gesamtabnahme am aktuellen Produktstand | OFFEN |
| Datenverlustschutz und Wiederherstellung | Gate 05 `PASS`, `registry/evidence/v0.12.2/gates/` | Mehrplattform- und Langzeit-Wiederherstellung | TEILBELEGT |
| Fehlerbehandlung und Sicherheit | Neue Gate-Identitätskontrolle auf Entwicklungszweig | CI auf finalem PR-HEAD; Issue #50 Branch-Schutz | IN PR / OFFEN |
| Design, Lesbarkeit, 800×600 und 200 % | UI-Verträge dokumentiert | Echte Screenshots, Zoom und Kontrast in Chromium/Firefox | BLOCKED |
| Tastatur und Barrierefreiheit | Statische UI-Verträge vorhanden | Reale Browser-/Screenreader-Interaktion | BLOCKED |
| Leistung und Dauerbetrieb | Gate 01 `PRECHECK_PASS` (5 Sekunden) | 8 Stunden realer Lauf, Ressourcenmessung | BLOCKED |
| Wartbarkeit und Quellcode-Regression | `quality` auf `main@e7e9ab16` grün | CI auf diesem Entwicklungszweig | TEILBELEGT |
| Paketierung und Installation | Linux-Paket und Mobile-Quellen im Repository | APK/iOS-Build, Installation auf echten Geräten | BLOCKED |
| Integration und GUI/Browser | Gate 02/03 dokumentiert `BLOCKED` | Echte Chromium-/Firefox-Abnahme | BLOCKED |
| Dokumentation und Release | `registry/PROJECT_STATUS.json`, Evaluator, README | Issue #110 Lineage; sieben echte Gates; Freeze | NO-GO |

**Wirkungsgrenze:** Code-/JSON-Tests erzeugen keine reale Gate-Evidence. Kein Merge/Release ohne grüne vorgeschriebene Prüfungen; persönliche Kubuntu-/Sichtabnahme erst unmittelbar vor Veröffentlichung.



### 🔐 PR #111 – ergänzter Sicherheits-Fix (24.10.2026)
- [x] Umgehung durch `.yaml`-Dateien und `uses:` ohne `@ref` reproduziert.
- [x] Beide Endungen und fehlende/dynamische Referenzen abgesichert.
- [x] Drei zusätzliche Regressionstests auf Entwicklungszweig ergänzt (insgesamt acht).
- [x] GitHub-CI auf Quell-HEAD c60f12ffbcb02ac0e9c736233e2c2ef96f1ce555: PASS (Lauf 40083337035).
- [ ] Vor Merge immer CI auf dem aktuellsten PR-HEAD und die P0-Abhängigkeiten prüfen.
- [ ] P0 #110 (Versionsherkunft) und #50 (Branch-Schutz) vor Integration klären.
- [ ] Reale Gates 01–04 und 06–07 bleiben offen; keine Zwischenabnahme.

### 🔐 Sicherheits-Gate: Actions-Referenzen (24.10.2026)
- [x] Fehler reproduziert: doppelt maskiertes `\s` übersprang echte `uses:`-Zeilen.
- [x] Erkennung im Entwicklungszweig korrigiert und fünf Regressionstests ergänzt.
- [x] Neue Tests im GitHub-Qualitätslauf `40036550235` auf Prüf-Head `27f1c9319c7f2830444e084e86f8ce9ec7693071` bestätigt.
- [ ] Nach grünem Gate und geprüftem Merge die Release-Pflichtmatrix aktualisieren; keine vorgezogene Endabnahme.


---

# 📚 HISTORISCHER STAND · NAQYA v0.3.16 · PRE-AUTOSAVE R3

- [x] r3-Plan eingefroren: `NAQYA-PRE-AUTOSAVE-ACCEPTANCE-v0.3.16-r3`
- [x] Quell-Head `dfa68c478ea3edd4465760e85013196f619e06d1` vollständig geprüft
- [x] Linux: realer Prozess-Kill → Recovery → 5.000 Datensätze PASS
- [x] Windows: realer Prozess-Kill → Recovery → 5.000 Datensätze PASS
- [x] macOS: realer Prozess-Kill → Recovery → 5.000 Datensätze PASS
- [x] Firefox: reale Browser-Kills + IndexedDB-Recovery + 5.000 Einträge PASS
- [x] Evidence-Merge nur für exakten Plan / exakte Quellen PASS
- [x] kanonischen Repository-Evaluator ausgeführt und tatsächlichen Zustand aufgezeichnet
- [x] PRE-AUTOSAVE als **gate-lokale Voraussetzung** bewiesen
- [ ] SAFE AUTOSAVE implementieren – **blockiert**, solange der kanonische Evaluator `NO-GO` meldet
- [ ] Dokumentations-Head erneut vollständig durch `quality` + Linux/Windows/macOS/Firefox + Evidence-Merge prüfen
- [x] PR #100 als überholt geschlossen (nicht gemergt)
- [x] PR #102 mit grüner finaler CI gemergt

> Kanonischer Repository-Status: **NO-GO**, Exit-Code `2`, weiterhin 1/7 reale Release-Gates. PRE-AUTOSAVE PASS hebt diesen Status nicht auf.

---

# ✅ **TODO – OI - PROVOWARE - IO**
## **Historische Entwicklungsroadmap / Funktionsinventar**

> Hinweis: Die folgenden Versionsabschnitte dokumentieren den Entwicklungsweg. Für den aktuellen Freigabestatus gelten ausschließlich der kanonische Release-Block oben und registry/PROJECT_STATUS.json.

> Legende: 🔴 P0 kritisch · 🟠 P1 sehr wichtig · 🟡 P2 wichtig · 🔵 P3 Ausbau  
> Regel: Ein Punkt ist erst **[x]**, wenn Implementierung **und Evidence** vorhanden sind.

---

## 🔴 **P0 – Fundament / Schutz / Datenintegrität**

- [x] V0.1 Anforderungen konsolidieren
- [x] V0.1 Architekturgrenzen festlegen
- [x] V0.1 Plattformadapter definieren
- [x] V0.1 Datenmodell entwerfen
- [x] V0.1 Gate-State-Machine definieren
- [x] V0.1 Entwicklungsdokumentation definieren
- [x] V0.1 Manifeststruktur definieren
- [x] V0.2 kanonische IDs und Schema-Versionierung implementieren
- [x] V0.2 atomare Datei-Schreibschicht implementieren
- [x] V0.3 zentrale Mutation Queue implementieren und Reihenfolge beweisen
- [x] V0.3 Mehrfachinstanz-/Lock-Schutz implementieren
- [x] V0.2 Prüfsummen für kritische Daten integrieren
- [ ] V0.2 4-Generationen-Rotation vollständig implementieren (Snapshot + Verify-Grundlage ist fertig)
- [x] V0.2 Backup separat öffnen + Integrity-Check automatisieren
- [x] V0.3 vollständigen Restore in frischen Projektordner + Inhaltsvergleich beweisen
- [x] V0.2 Soft-Delete/Papierkorb-Datenzustand implementieren
- [x] V0.3 Undo/Redo-Semantik implementieren und beweisen
- [ ] V0.4 Undo/Redo-Journal persistent an Domainmutationen anbinden
- [x] V0.3 Crash-/Transaction-Kill-Matrix aufbauen und Kernphasen beweisen
- [x] V0.3 Disk-full/Permission-denied klassifizieren + Read-only Preflight beweisen
- [ ] Plattform-Gate: echte OS-native Disk-full/Read-only/Permission-Injection auf Linux/Android/iOS
- [ ] V0.2 Import-/Export-Paket mit Version und Integritätsmanifest definieren
- [ ] V0.2 Privacy-Filter für Debugpakete implementieren
- [ ] V0.2 PIN-Hinweis und PIN-Recovery-Konzept implementieren
- [ ] V0.2 Zeit-/Zeitzonen-/DST-Verträge festlegen

## 🟠 **P1 – Produktkern**

- [ ] Textmemo CRUD
- [ ] feste Titel-Textdatei im Projektordner mit Append über Enter/Button
- [ ] Sprung zur Textdatei / Standardeditor-Adapter
- [ ] Sprachmemo-Aufnahme + sichere Dateiverwaltung
- [ ] Todo + Termin + Erinnerung + Archiv
- [ ] Kalender Tag/Woche/Monat/Jahr
- [ ] 5 editierbare Kalenderfarben + Legende
- [ ] persistente Tagfärbung in Monatsansicht
- [ ] nächste 10 Aufgaben/Termine im Header-Dashboard
- [ ] globale Suche + Filter + Tags + Favoriten
- [ ] unterminierte Notizen
- [ ] PDF-/Dokumentenbetrachter
- [ ] kontrollierter Dokumenteditor
- [ ] Textdokument erstellen + PDF exportieren
- [ ] Audio-Player + persistente Playlist
- [ ] Zitatverwaltung + 10-Minuten-Rotation
- [ ] Profile + PIN
- [ ] Einstellungen persistent
- [ ] 4 Themes
- [ ] Schriftgrößen + Bereichszoom
- [ ] 3 Hilfs-/Konfigurationsmodi

## 🟡 **P2 – Laienführung / Qualität / Accessibility**

- [ ] Guided First Start
- [ ] Berechtigungs-Preflight
- [ ] Projektordner prüfen/erstellen/reparieren
- [ ] System-/Display-/Capability-Scan
- [ ] automatische Adapterauswahl
- [ ] kontrastgesicherte UI-Tokens
- [ ] Tooltips außerhalb von Bedienelementen
- [ ] leere Zustände mit nächster Aktion
- [ ] Accessibility-Gate
- [ ] Keyboard-/Touch-/Maus-Matrix
- [ ] Screenreader-Beschriftungen
- [ ] Responsive-Acceptance-Matrix
- [ ] 200-%-Zoom-Tests
- [ ] Performance-Budgets
- [ ] 1k/10k/100k Datensatz-Stresstest
- [ ] Belohnungssystem mit echten Statistiken
- [ ] Level-/Fleiß-Punkte + ironische Level-Sprüche

## 🔵 **P3 – Entwickler-, Diagnose- und Ausbauplattform**

- [ ] versteckbarer Entwicklerbereich
- [ ] Diagnose-Center
- [ ] detaillierter Crash-/Exit-Bericht als TXT im Standardeditor
- [ ] Lösungshinweise im Bericht
- [ ] Self-Repair-Regelwerk
- [ ] BRAIN-Einlesung + Konsolidierung
- [ ] Regression Registry
- [ ] Golden-Screenshot-/Layout-Regression
- [ ] Testdaten-Generator
- [ ] reproduzierbarer Release Builder
- [ ] SBOM + Lizenzbericht
- [ ] Release-Prüfsummen
- [ ] Autoformatter/Linter
- [ ] Dokumentations-Drift-Gate
- [ ] Manifest-Drift-Gate
- [ ] File-Status-Registry-Gate
- [ ] plattformspezifische Reminder-Acceptance
- [ ] später optional echte Profilverschlüsselung

---

## 📌 **Definition of Done**

Ein TODO darf nur abgehakt werden, wenn:

- [ ] Code/Artefakt vorhanden
- [ ] PRE- und POST-Bedingungen geprüft
- [ ] Fehlerpfad geprüft
- [ ] automatischer Regressionstest vorhanden
- [ ] Evidence referenziert
- [ ] README/TODO/CHANGELOG/PROJECT_STATUS synchronisiert
- [ ] Auswirkungen auf Datenschutz, Recovery und Accessibility geprüft


## 🟢 V0.4 Domain Gate
- [x] Memo CRUD Domainkern
- [x] Todo Domainkern mit Termin-/Reminder-Regeln
- [x] Kalender-Datenkern
- [x] exakt fünf editierbare Kalenderfarben
- [x] persistente Tagesfärbung
- [x] nächste-10-Aggregation
- [x] persistentes Undo/Redo an Domainmutationen
- [ ] UI Tag/Woche/Monat/Jahr
- [ ] UI Header-Darstellung nächste 10


---
## 🟢 V0.5 – ABGESCHLOSSEN
- [x] Schema V2 und Migration V1→V2
- [x] Profile anlegen
- [x] 4-stelligen PIN validieren und gesalzen hashen
- [x] PIN prüfen und Zugriffsversuche protokollieren
- [x] PIN-Wechsel nur nach aktuellem PIN
- [x] persistente 4 Themes
- [x] persistente Schrift-Skalierung 80–200 %
- [x] persistenter Hilfemodus 1/2/3
- [x] externe Pfadbestätigung als nicht abschaltbare Schutzregel
- [x] Projektordner prüfen/erstellen + Schreibprobe + Speicherprüfung
- [x] Guided First Start State Machine
- [x] Start-Checkpoint im Projektordner
- [x] Capability-/Permission-Verträge Linux/Android/iOS
- [x] deutsche UI-/Hilfetexte als versionierte JSON-Ressource
- [x] kombinierte Regression V0.1–V0.5

## 🔵 V0.6 – NÄCHSTER SCHRITT
- [ ] responsive Presentation Shell
- [ ] Header-Dashboard
- [ ] Menü-/Schnellstartleiste
- [ ] Footer mit Tool/Debug/Log-Status
- [ ] leere Arbeitsfläche
- [ ] linke/rechte adaptive Bereiche bzw. Drawer für Mobile
- [ ] Theme-Tokens und Kontrast-Gate
- [ ] Schrift-/Bereichszoom darstellen
- [ ] noch keine direkte Fachlogik in Views


## 🟢 V0.6 – Presentation Shell
- [x] responsives Dashboard-Grundgerüst
- [x] Header-Dashboard
- [x] Hauptmenü
- [x] Schnellstartleiste
- [x] leerer modularer Arbeitsbereich
- [x] Kontext-/Infoleiste
- [x] kleiner Debug-/Logging-Footer
- [x] Mobile Drawer
- [x] Desktop-/Kompakt-/Mobil-Breakpoints
- [x] 4 Theme-Tokens
- [x] Kontrast-Acceptance
- [x] Schrift 80–200 %
- [x] Bereichszoom 80–150 %
- [x] Reduced-Motion/Fokus/Skip-Link
- [x] UI enthält keine Domain-/SQLite-Schreiblogik
- [ ] Browser-Runner: Desktop/Mobil/Kompakt Screenshot-Evidence (Container-Browser hier blockiert)
- [x] statische Desktop/Mobil/Kompakt Responsive-Contracts
- [ ] V0.7 Memo-Service anbinden
- [ ] V0.7 Todo-Service anbinden
- [ ] V0.7 Kalender-Service anbinden
- [ ] V0.7 Reminder-/Share-/Standardeditor-Adapter in UI-Flows


## 🟢 V0.7 SERVICE-UI-BINDING
- [x] lokaler Application API Service
- [x] Memo-UI anbinden
- [x] Todo-UI anbinden
- [x] Kalender-UI anbinden
- [x] Header-Schnelleingabe in feste TXT
- [x] nächste 10 echte Todo-/Termin-Daten
- [x] Papierkorb-Fluss
- [x] Undo/Redo-Fluss
- [x] Linux Standardeditor-/Öffnen-Adapter
- [x] Linux Share-Adapter ohne Auto-Versand
- [x] Linux Reminder-Referenzadapter
- [ ] V0.8 Memo/Todo/Termin Edit-UI
- [ ] V0.8 Monatskalender Tag-Klick-Färbung
- [ ] V0.8 echte Browser-E2E Firefox + Chromium
- [ ] V0.8 Debug-/Diagnosepaket mit Privacy-Vorschau

## 🟢 V0.8 – abgeschlossen
- [x] Memo bearbeiten
- [x] Todo bearbeiten
- [x] Termin bearbeiten
- [x] echter Monatskalender
- [x] Tag per Klick persistent einfärben
- [x] fünf Kalenderfarben/Titel editierbar
- [x] Papierkorb-Wiederherstellung
- [x] persistentes Undo/Redo weitergeführt
- [x] Diagnose-Privacy-Vorschau
- [x] lokale Diagnose-TXT nur nach Bestätigung
- [x] Browser-Acceptance-Skript für 390/768/1366/1920
- [ ] Chromium Visual Gate auf uneingeschränktem lokalen Runner wiederholen
- [ ] Firefox-E2E auf Runner mit installierter Firefox-Engine

## 🔵 Nächster Slice V0.9
- [ ] Sprachmemo-Aufnahmeadapter
- [ ] Audio-Asset-Manifest + Recovery
- [ ] PDF-/Dokumentenbetrachter
- [ ] sichere Dokumentbearbeitung
- [ ] persistente Audio-Playlist
- [ ] Asset-Quota/Storage-Dashboard

## 🟢 V0.9 – Asset Safety
- [x] Audio-Asset-Manifest
- [x] Dokument-Asset-Manifest
- [x] sichere Temp→Commit-Pipeline
- [x] SHA-256 Asset-Prüfung
- [x] Asset-Quota
- [x] beschädigte Asset-Quarantäne
- [x] Asset-Backup mit Hash-Nachprüfung
- [x] persistente Playlist-Grundlage
- [x] UI-Grundbindung für Audio/Dokumente
- [ ] Native Sprachaufnahme Android/Linux/iOS Capability Gate
- [ ] eingebetteter PDF-/Dokumentenviewer
- [ ] kontrollierter Dokumenteditor

## 🔵 V0.10
- [ ] Tagesansicht
- [ ] Wochenansicht
- [ ] Jahresansicht
- [ ] echte Reminder-Acceptance
- [ ] Accessibility Browser Gate
- [ ] Linux/Android/iOS Evidence

## 🟢 V0.10 – Kalender / Reminder / Plattform
- [x] Tagesansicht
- [x] Wochenansicht
- [x] Monatsansicht
- [x] Jahresansicht
- [x] Reminder-Fälligkeit
- [x] Reminder-Dedup
- [x] Linux Capability Runtime Probe
- [x] Android Capability Contract
- [x] iOS Capability Contract
- [x] Accessibility Browser Gate automatisiert
- [ ] Chromium Visual/A11y Evidence
- [ ] Firefox Visual/A11y Evidence
- [ ] Android echte Device-Evidence
- [ ] iOS echte Device-Evidence

## 🔵 V0.11
- [ ] native Sprachaufnahme
- [ ] echter PDF-/Dokumentenviewer
- [ ] kontrollierter Dokumenteditor
- [ ] Linux-Paket/portable Start
- [ ] Android Packaging
- [ ] iOS Packaging-Konzept und Build-Gate

## 🟢 V0.11 – Native Media & Packaging
- [x] Linux Audio-Aufnahmestaging
- [x] Audio Temp→Commit über AssetManager
- [x] synthetische FFmpeg-Aufnahme-Acceptance
- [ ] reales Mikrofon auf Ziel-Linux-System nachweisen
- [x] PDF read-only Viewer-Endpunkt
- [x] TXT/MD revisionsgesicherter Editor
- [x] Asset-Revisionshistorie
- [x] HTML5-Audioplayer
- [x] Linux Portable TAR.GZ
- [ ] Linux Portable Health-Start
- [x] Android Buildstruktur + Permission Manifest
- [ ] Android SDK-Build + Device Acceptance
- [x] iOS Info.plist + Packaging-/Permission-Konzept
- [ ] Xcode-Build + iPhone-X/iOS-16.7.x Acceptance

## 🔴 V0.12 Release Candidate Hardening
- [ ] vollständige Failure-Matrix erneut gegen RC
- [ ] 100k-Datensatz-/Performance-Test
- [ ] große Asset-/Quota-/Backup-Stresstests
- [ ] Restore aus vollständigem Releaseprojekt
- [ ] Cross-Platform Acceptance Matrix
- [ ] Release Manifest + SBOM + Prüfsummen
- [ ] GO/NO-GO Gate

## 🟢 V0.12 – RC HARDENING KERN
- [x] vollständige Kern-Regression 89/89
- [x] 100.000-Datensatz-Stresstest
- [x] 40 große Audio/PDF-Assets / ca. 80 MiB
- [x] Disk-full Failure-Injection
- [x] Permission-denied Failure-Injection
- [x] Asset-Kill an vier Commit-Phasen
- [x] beschädigtes DB-Backup ablehnen
- [x] beschädigtes Asset quarantänisieren
- [x] vollständiger DB+Asset-Restore in frischen Projektordner
- [x] V0.10-kompatibles Schema-v2-Upgrade-Fixture
- [x] Startup-/Memory-/Query-Budgets
- [x] Linux Portable E2E
- [x] SBOM
- [x] Release-/Evidence-Manifeste
- [x] GO/NO-GO Dashboard

## 🔴 Pflicht vor V1.0 RC
- [ ] 8h+ Langzeit-/Endurance-Test
- [ ] Chromium Visual/A11y auf uneingeschränktem Runner
- [ ] Firefox Visual/A11y
- [ ] Android natives Build + reales Gerät
- [ ] iOS Xcode Build + reales iPhone X / iOS 16.7.x
- [ ] physische Mikrofonaufnahme auf Zielsystem
- [ ] native Disk-full-/Read-only-Tests auf Zielsystemen


## 🔒 V0.12.1 – RELEASE-GATE CLOSURE
- [x] Feature Freeze technisch/dokumentarisch aktivieren
- [x] automatischen 7/7-GO-Evaluator erstellen
- [x] 8h-Soak-Runner + Preflight erzeugen
- [x] Soak-Preflight: 5,02 s / 414 Operationen / Integrity OK
- [ ] **Gate 01:** vollständiger 8h-Soak
- [ ] **Gate 02:** Chromium echtes App-E2E
- [ ] **Gate 03:** Firefox echtes App-E2E
- [ ] **Gate 04:** Linux physische Mikrofonaufnahme
- [x] **Gate 05:** echter Linux Storage-Failure: ENOSPC + EROFS + App-Recovery
- [ ] **Gate 06:** Android echtes APK + Gerät
- [ ] **Gate 07:** signiertes iOS-App + iPhone X / iOS 16.7.x
- [x] 29/29 Regression-Sanity auf V0.12.1
- [ ] V1.0 RC erst nach 7/7 PASS

### Blocker mit Architekturwirkung
- [x] Historischer Blocker `BUILD_STRUCTURE_ONLY` in V0.12.2 beseitigt: echte Android-Runtime-Quelle vorhanden; APK/Device-Evidence bleibt offen.
- [x] Historischer Blocker `BUILD_CONCEPT_ONLY` in V0.12.2 beseitigt: echtes Xcode-App-Target vorhanden; Build/Signing/Device-Evidence bleibt offen.


## 📱 V0.12.2 – MOBILE RUNTIME COMPLETION · Variante 2
- [x] Feature-Freeze-Ausnahme strikt auf Plattform-Parität begrenzen
- [x] gemeinsame UI in Android/iOS Bundle synchronisieren
- [x] Mobile API Adapter statt localhost-Python-Abhängigkeit
- [x] persistente IndexedDB-Domainruntime
- [x] Memo/Todo/Kalender/Papierkorb/Undo/Redo mobil
- [x] profilgetrennte Mobile-Daten
- [x] Profilwahl und Profilerstellung
- [x] 4-stelliger PIN mit PBKDF2-SHA256 + Salt
- [x] erneute PIN-Abfrage pro App-Session
- [x] fünf Kalenderfarben + Tagesfärbung mobil
- [x] Reminder Scheduling/Cancel Native Bridge
- [x] Android MediaRecorder Bridge
- [x] iOS AVAudioRecorder Bridge
- [x] Android Share Intent + Dateiauswahl
- [x] iOS Activity Share + WKWebView-Dateiauswahl
- [x] mobile Asset-SHA-256 + Quota + TXT/MD Revisionen
- [x] Mobile Diagnose-Privacy
- [x] bis zu vier strukturierte Mobile-Backupgenerationen
- [x] Cross-Runtime-Parity-Test Python ↔ Mobile
- [x] Android Device-Acceptance-Harness für Mikrofon/Reminder/Persistenz
- [x] iPhone Device-Acceptance-Harness für Mikrofon/Reminder/Persistenz
- [x] Android Buildskript
- [x] iOS Xcode-Projekt + Buildskript
- [x] Desktop Regression nach Mobile-Port: 78/78
- [ ] Android SDK Release-APK bauen
- [ ] Gate 06 auf echtem Android-Gerät PASS
- [ ] Xcode Release-App bauen und signieren
- [ ] Gate 07 auf echtem iPhone X / iOS 16.7.16 PASS
- [x] vierfache Binär-Asset-Backupstrategie auf Mobile final abgenommen: 4 Generationen + SHA-256 + Restore
- [ ] übrige Release-Gates 01–04 schließen
- [ ] V1.0 RC ausschließlich nach 7/7 realen Gates + Mobile-Backup-Abnahme

## 🟢 V0.12.2 – Release-Konsolidierung
- [x] Statusregistry auf V0.12.2 synchronisiert
- [x] Versionsregistry auf V0.12.2 synchronisiert
- [x] Mobile Source Acceptance erneut grün
- [x] Cross-Runtime-Parität erneut grün
- [x] vier vollständige Mobile-Backupgenerationen mit Binär-Assets geprüft
- [x] Android Runtime Source ZIP erzeugt
- [x] iOS Xcode Source ZIP erzeugt
- [x] Release-Manifeste aktualisiert
- [x] SHA-256-Artefaktmanifest erzeugt
- [ ] Android APK auf echtem Android-SDK bauen
- [ ] Android-Gerät Acceptance Gate 06
- [ ] iOS .app auf macOS/Xcode bauen und signieren
- [ ] iPhone X / iOS 16.7.16 Acceptance Gate 07
- [ ] Gate 01 echter 8h-Soak
- [ ] Gate 02 Chromium auf uneingeschränktem Runner
- [ ] Gate 03 Firefox
- [ ] Gate 04 physisches Linux-Mikrofon

## 🟢 V0.12.2.1 – Startup-Port-Hotfix
- [x] Portkollision vor Serverstart erkennen
- [x] keine fremden Prozesse automatisch beenden
- [x] freien Ersatzport automatisch wählen
- [x] strikten Portmodus anbieten
- [x] Startup-Evidence schreiben
- [x] API-Version aus kanonischer Versionsregistry lesen
- [x] Collision-Smoke gegen tatsächlich belegten Socket

## 🟢 V0.12.2.2 – Release UI Consistency
- [x] alle sichtbaren Versionsfelder an eine kanonische Quelle binden
- [x] `0.8.0`-Drift entfernen
- [x] Statuskacheln vollständig lesbar machen
- [x] Backupstatus aus realem Zustand ableiten
- [x] Quickbar vertikale Scrollbar verhindern
- [x] Bereichszoom 80–200 % responsiv staffeln
- [x] Sprachmemo-Technikdaten einklappen
- [x] Desktop-Dateiauswahl als Primärworkflow
- [x] manuellen Dateipfad auf Profi-Fallback reduzieren
- [ ] reale Screenshot-Acceptance auf Linux-Zielrechner nach Einspielen des Hotfix

## 🟢 V0.12.2.2 – Entwicklungs-info UI
- [x] Kontrastfarbe in Eingabefeldern
- [x] Größen und Lesbarkeit der linken Schnellnavigation optimiert
- [x] Darstellungseinstellungen oben ins Dashboard verschoben
- [x] Darstellungseinstellungen visuell hervorgehoben
- [x] Theme und Schrift profilpersistent angebunden
- [x] Arbeitsbereich-Zoom 80–200 % mit Layout-Tiers
- [x] horizontales Überlaufen im Arbeitsbereich hart verhindert
- [x] Grid-/Flex-Kinder gegen Randüberlauf gehärtet
- [x] Kalender-/Formular-/Listenansichten für hohe Zoomstufen angepasst
- [x] Android-/iOS-WebAssets auf finalen UI-Stand synchronisiert
- [ ] reale Chromium-/Firefox-Screenshotmatrix auf Zielrechner

## 🟢 V0.12.2.3 – UI Simplification & Input Guidance
- [x] Eingabefelder auf neutrale Nicht-Markenfarbe umgestellt
- [x] sichtbaren Fokuszustand neutral und kontrastreich gestaltet
- [x] optionale Beispiele/Vorgaben für alle benutzbaren Eingabefeld-Kategorien
- [x] Datum-/Zeit-/Select-/Checkbox-Felder mit sichtbaren optionalen Hilfen
- [x] Versionsinformation auf genau eine sichtbare Stelle reduziert
- [x] Statuskacheln von vier auf drei reduziert
- [x] Dashboard von sechs auf vier Hauptkarten reduziert
- [x] Einstellungen auf Hilfemodus vereinfacht
- [x] linke Schnellnavigation ohne horizontale Mini-Scrollbar
- [x] Navigation für große Schriftstufen proportional verbreitert
- [x] Darstellungseinstellungen oben im Dashboard belassen und kompakter hervorgehoben
- [x] Grid/Flex/Listen/Kalender gegen Randüberlauf gehärtet
- [x] Zoom 80–200 % mit Neuordnung statt bloßer Skalierung
- [x] Android-/iOS-WebAssets synchronisiert
- [x] realer All-Views-Visual-Runner erstellt
- [ ] `RUN_VISUAL_ACCEPTANCE_LINUX.sh` auf realem Linux-Zielrechner ausführen

## Sicherheits- und Bedienprüfung 01.11.2026
- [x] 01.11.2026 | Sicherheit | Oberflächenpfade begrenzen | prüfen: GET/HEAD und kodierte Pfade | fertig wenn: externe Pfade HTTP 403 liefern.
- [x] 01.11.2026 | Sicherung | Generationen tatsächlich prüfen | prüfen: Hash, SQLite, Medien und Restore-Metadaten | fertig wenn: falsche Sicherungen kein READY erzeugen.
- [x] 01.11.2026 | Bedienung | Kleines Fenster bei 100/150/200 Prozent | prüfen: Memo speichern, bearbeiten, Papierkorb, Wiederherstellen | fertig wenn: alle drei Chromium-Fälle ohne Überlauf bestehen.
- [ ] 01.11.2026 | Abnahme | Reale Zielsystem-Gates schließen | prüfen: kanonischer Evaluator | fertig wenn: alle sieben echten Gates PASS sind.

- [x] 01.11.2026 | Sicherung | Statusprüfung strikt lesend halten | prüfen: echte WAL/SHM, Journal-Verknüpfungen und Dateibaumvergleich | fertig wenn: 15 Sicherheitsfälle bestehen und Statusabrufe keine Sicherungsdatei verändern.
