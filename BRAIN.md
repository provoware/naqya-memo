# 🧠 BRAIN.md
## Persistentes technisches Erfahrungs- und Fehlerwissen

> Nur belastbare Erkenntnisse speichern. Einträge erhalten Zeit, Kategorie, Ursache, Regel, Regression und Status.

### Schema
`[Zeit] [ID] [Kategorie] [Status]`
- Beobachtung:
- Ursache:
- Lösung:
- Vorbeugeregel:
- Regressionstest:
- Betroffene Komponenten:
- Gültig seit/bis:
- Evidence:

---

[2026-12-29] [BRAIN-ANDROID-APK-IDENTITY-20261229] [RELEASE-GATE-SAFETY] [REPRODUCED]
- Befund: Exitcode/Versionsname und nichtleere PID reichten für PASS; APK-Signatur, Debugflag und installierte Identität fehlten.
- Schutz: SHA-256, gültige getrennte Signer-Fingerabdrücke und SDK-Manifestprüfung vor Installation; privater Pull der einzelnen base.apk, PID-Vertrag und kanonische Evidence-Felder.
- Evidence: 24 Android-, 26 Evidence- und 3 Preflight-Tests mit synthetischen Daten bestanden. Keine reale Geräte-Evidence; V0.12.2 NO-GO. Kein Beweis der vertrauenswürdigen Herausgeberidentität ohne unabhängigen Zertifikat-Pin.

---

[2026-11-02] [BRAIN-GATE06-INSTALL-OUTPUT-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED-IN-SOURCE]
- Befund: Debug- und Release-Installation prüften nur den ADB-Exitcode; eine widersprüchliche Failure-Ausgabe mit Exitcode 0 konnte die spätere Paketprüfung erreichen.
- Schutz: Beide Installationsschritte verlangen abschließende Success-Zeile und Exitcode 0, sonst BLOCKED mit Fehlerklasse und failed_step=install -r.
- Regression: zwei simulierte Negativfälle für Debug- und Release-APK; keine nachfolgende Paketabfrage. Physische Android-Abnahme weiterhin offen, NO-GO (1/7).

[2026-11-02] [BRAIN-GATE06-ACCEPTANCE-ADB-EXIT-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED-IN-SOURCE]
- Befund: Die erste Debug-APK-Versionsabfrage verwendete ADB-stdout ohne Rückgabecodeprüfung. Ein fehlerhafter Befehl mit plausibler Teil-Ausgabe konnte den weiteren Geräteabnahmelauf erreichen.
- Schutz: Fehlercode bei `dumpsys package` vor Logcat/Release führt zu `BLOCKED`, `ACCEPTANCE_METADATA_QUERY_FAILED` und eindeutigem Schritt.
- Regression: synthetischer Fehlercode 1 mit `versionName=0.12.2`, ohne spätere Logcat-/Release-Abnahme; echte Hardwareprüfung ausstehend, NO-GO (1/7).

[2026-11-02] [BRAIN-GATE06-RELEASE-ADB-EXIT-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED-IN-SOURCE]
- Befund: Release-Paketversion und Prozessnummer wurden aus ADB-stdout übernommen, ohne den Rückgabecode der beiden Abfragen zu prüfen. Fehlerhafte Abfragen mit plausiblen Teil-Ausgaben konnten dadurch einen falschen PASS begünstigen.
- Schutz: Fehlercode bei `dumpsys package` oder `pidof` setzt `BLOCKED`, Fehlerklasse und Schritt; keine Freigabe anhand ungeprüfter Ausgabe.
- Regression: zwei simulierte Negativfälle mit Fehlercode 1 und korrekter Schein-Ausgabe; Quality-Nachweis im PR. Physisches Android-Gerät weiterhin nicht geprüft, NO-GO (1/7).

[2026-11-02] [BRAIN-GATE06-LOGCAT-EXITCODE-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED-IN-SOURCE]
- Befund: `logcat -d` konnte mit Fehlercode enden, während die Teil-Ausgabe plausible `PASS`-Zeilen enthielt; die Auswertung prüfte nur Text und nicht den Rückgabecode.
- Schutz: Beide Log-Lesephasen erzwingen Rückgabecode 0; sonst `BLOCKED`, `LOGCAT_READ_FAILED`, eindeutiger Schritt und keine Release-Installation.
- Regression: zwei synthetische Fälle mit Exitcode 1 und gefälschtem PASS-Text in `test_android_stale_evidence_gate.py`; GitHub Quality auf Quell-HEAD `2f939501` PASS (41454237043), finaler Dokumentations-HEAD erneut zu prüfen; reale Hardware-Abnahme getrennt.
- Risiko: Ein erfolgreicher ADB-Rückgabecode beweist für sich allein keine Echtheit der Log-Zeilen. Release weiterhin NO-GO, 1/7 reale Gates.

[2026-11-02] [BRAIN-GATE06-UNINSTALL-PRECONDITION-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED-IN-SOURCE]
- Befund: `adb uninstall` wurde ohne Prüfung des Ergebnisses ausgeführt; trotz fehlgeschlagener Debug-APK-Entfernung konnte der signierte Release-Test beginnen.
- Schutz: Exitcode 0 und `Success` sind Pflicht, sonst `BLOCKED` mit `DEBUG_APK_UNINSTALL_FAILED`; keine Release-Installation.
- Regression: zwei synthetische Negativfälle in `test_android_stale_evidence_gate.py`; Quality-CI am endgültigen PR-HEAD erforderlich.
- Grenze: kein reales Android-Gerät oder signiertes APK geprüft; 1/7 echte Gates, NO-GO.

[2026-11-02] [BRAIN-GATE06-SDK-METADATA-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED-IN-SOURCE]
- Befund: Leere SDK-Ausgabe wurde als 0 interpretiert; nichtnumerische Ausgabe konnte einen unbehandelten ValueError auslösen. Beides verhindert die sichere Auswahl der Android-13+-Benachrichtigungsberechtigung.
- Schutz: SDK-Rückgabecode und positive Dezimalzahl vor APK-Installation prüfen; sonst BLOCKED mit Fehlerklasse und betroffenem Schritt.
- Regression: drei synthetische Negativfälle in test_android_stale_evidence_gate.py; CI auf Patch-Commit 32ff8e21 erfolgreich (41407190034); finaler Dokumentations-HEAD gesondert zu prüfen.
- Grenze: keine reale Android-Geräteabnahme, weiterhin NO-GO und 1/7 echte Gates.

[2026-11-02] [BRAIN-GATE06-ADB-FAILCLOSED-20261102] [RELEASE-GATE-ROBUSTHEIT] [REPRODUCED-IN-CODE]
- Beobachtung: `cmd()` in Gate 06 setzt zwar ein Zeitlimit, fängt `TimeoutExpired` und `OSError` aber nicht ab; die abschließende BLOCKED-Ursache fehlt bei diesen ADB-Abbrüchen.
- Ursache: Nur `adb devices` hatte einen expliziten Fehlerfang, spätere Gerätebefehle nicht.
- Abhilfe: Zentraler ADB-Aufruf speichert `failure_class`, `failed_step` und BLOCKED-Evidence; keine automatische Wiederholung nach Gerätefehler.
- Regression: `tests/release_gate/test_android_stale_evidence_gate.py` (drei zusätzliche synthetische Negativfälle); GitHub Quality für PR #140 erfolgreich; finale PR-HEAD-Prüfung weiterhin verbindlich.
- Risiko: Physisches Gerät und APKs nicht verfügbar; Gate 06 bleibt bis echter Abnahme BLOCKED.

[2026-11-02] [BRAIN-GATE-PREFLIGHT-MUTATION-20261102] [RELEASE-GATE-SAFETY] [CONFIRMED]
- Beobachtung: `RUN_GATE_PREFLIGHT.sh` rief tatsächlich alle sieben Gate-Programme auf, darunter lang laufende und Android-/iOS-Geräteaktionen.
- Ursache: Vorprüfung und reale Abnahme waren technisch nicht getrennt; Gate-Skripte können Nachweise überschreiben und Android-Anwendungsdaten für Akzeptanztests zurücksetzen.
- Abhilfe: Neue reine Voraussetzungskontrolle `check_real_gate_readiness.py`; Shell-Einstieg startet nur diese Datei, keine Geräte-/Datenoperationen.
- Prüfung: Regression testet sechs Gates, Fehlerstatus, unbekannte Gate-ID sowie SHA-256-Unveränderlichkeit aller kanonischen Gate-Dateien.
- Grenze: FOUND ist niemals Hardware-/Browser-PASS; reales Prüfen separat und Nutzer-Endabnahme allerletzt.

[2026-11-02] [BRAIN-0044] [RELEASE-EVIDENCE-PATH-SYMLINK] [REPRODUCED]
- Beobachtung: Ein direkter Datei-Symlink wurde abgewiesen, ein Symlink des übergeordneten Evidence-Ordners jedoch vor dem Patch nicht geprüft.
- Ursache: Die bisherige Prüfung untersuchte ausschließlich `path.is_symlink()` am Blattpfad.
- Schutz: Jede Pfadkomponente ab Projektwurzel vor dem Lesen prüfen; umgeleitete Gate- und Mobile-Source-Pfade werden INVALID_EVIDENCE.
- Regression: zwei synthetische Negativfälle, die vormals durch den Elternordner auf eine PASS-Datei umleiten konnten.
- Restrisiko: Kein unabhängiger Echtheitsnachweis für normale JSON-Dateien; keine physische Geräteabnahme. konsolidierte Integration, noch nicht in main.

## 2026-11-01 – Gate-07-Falschpositiv aus Konsolentext
- **CONFIRMED (Quellcode):** Der iOS-Prüfer akzeptierte `run_result` und `verify_result` allein anhand `mode/status=PASS`, obwohl die native JS-Abnahme weitere Felder liefert. Dadurch konnten leere Konsolenmeldungen zu einem falschen Geräte-PASS führen.
- **Fix im Entwurf:** Mindestfelder aus dem tatsächlichen iOS-Acceptance-Vertrag validieren; synthetische Negativ- und Positivtests in Quality-CI ausführen.
- **Grenze:** Ein korrekt geformter Konsolentext ist kein unabhängiger Herkunftsnachweis; echte physische iPhone-X-Abnahme bleibt erforderlich.

[2026-11-01] [BRAIN-0044] [ANDROID-PASS-STRUCTURE] [REPRODUCED]
- Beobachtung: GATE_06_ANDROID_DEVICE.json mit nur Gate-ID und PASS wurde vom kanonischen Evaluator akzeptiert.
- Ursache: read_gate() pruefte Android-PASS nicht auf Debug-/Release-Geraetenachweise.
- Schutzregel: Vollstaendige Felder aus dem bestehenden physischen Gate-06-Pruefer verlangen; fehlende und widerspruechliche Angaben als INVALID_EVIDENCE melden.
- Regression: synthetischer Minimal-PASS, Voll-PASS, 17 unvollstaendige/widerspruechliche Faelle und BLOCKED-Status; keine reale Geraeteabnahme.
- Betroffene Komponenten: tools/release_gate/evidence_contract.py und tests/release_gate/test_gate_evidence_contract.py.
- Release: 1/7 reale Gates, NO-GO. Strukturpruefung beweist keine Herkunft oder Unveraenderlichkeit der JSON-Datei.

[2026-11-01] [BRAIN-0044] [MICROPHONE-EVIDENCE-CONTRACT] [REPRODUCED]
- Beobachtung: Ein nacktes Gate-04-JSON mit `status=PASS` wurde bisher als echte Mikrofonabnahme gezählt.
- Ursache: Der gemeinsame Evidence-Vertrag prüfte für Gate 04 nur Identität und Status.
- Schutz: PASS benötigt Aufnahmedauer, positive Bytes, Asset-ID und gültige SHA-256-Form; fehlende Felder ergeben INVALID_EVIDENCE.
- Regression: sechs synthetische Positiv-/Negativfälle im bestehenden Quality-Workflow; echte Hardware und Herkunft nicht bewiesen.
- Betroffene Komponenten: `tools/release_gate/evidence_contract.py`, `tests/release_gate/test_gate_evidence_contract.py`.
- Release-Gates: unverändert 1/7 PASS, NO-GO; Änderung nur im konsolidierte Integration.

[2026-11-01] [BRAIN-0044] [STORAGE-GATE-PASS-CONTRACT] [REPRODUCED]
- Beobachtung: Ein synthetisches Gate-05-JSON mit nur Gate-ID und `status=PASS` wurde vom bestehenden Evaluator als gültiger Erfolg gezählt.
- Ursache: Der Evidence-Vertrag prüfte die Pflichtfelder des 8h-Gates, nicht aber die zwei Kernel-Speicherfehlerproben und die Anwendungs-Recovery-Matrix von Gate 05.
- Lösung: Fehlende oder widersprüchliche Gate-05-PASS-Pflichtfelder ergeben `INVALID_EVIDENCE`; vorhandene kanonische Evidence bleibt strukturell gültig.
- Vorbeugeregel: Ein Statusfeld allein ist kein Nachweis. Diese Quellprüfung authentifiziert keine physischen Tests.
- Regressionstest: fehlende Proben, falsche/Bool-Fehlernummer, fehlgeschlagene Recovery-Matrix, vollständige Struktur in `tests/release_gate/test_gate_evidence_contract.py`.
- Betroffene Komponenten: `tools/release_gate/evidence_contract.py`, Release-Evaluator, Statuskonsolidierung.
- Release-Gates: unverändert 1/7 PASS, NO-GO; physische Abnahme weiterhin erforderlich.


[2026-11-01] [BRAIN-0044] [FIREFOX-STALE-PASS] [REPRODUCED]
- Beobachtung: Eine Unterbrechung vor dem bisherigen Abschluss-Schreibvorgang beließ einen früheren Firefox-Gate-PASS unverändert.
- Ursache: `GATE_03_FIREFOX.json` wurde erst nach `shutil.which` und `firefox --version` aktualisiert.
- Schutzregel: Vor externen Firefox-Proben zuerst `BLOCKED` schreiben; nur echte Browser-E2E-Evidence darf später `PASS` belegen.
- Regression: zwei simulierte Startunterbrechungen und ein Normalfall ohne Firefox, keine reale Browserfreigabe.
- Betroffene Komponenten: `tools/release_gate/gate_03_firefox.py`, `tests/release_gate/test_firefox_stale_evidence_gate.py`.
- Release-Gates: 1/7 PASS, NO-GO.



[2026-11-01] [BRAIN-CHROMIUM-SCREENSHOT-20261101] [RELEASE-GATE-FALSE-PASS] [REPRODUCED]
- Beobachtung: Eine neue Bilddatei von einem Fake-Chromium und ein HTTP-Server ohne funktionsfähige Memo-App reichten für Gate-02-PASS.
- Ursache: Die Gate-Entscheidung verwechselte das Erstellen eines Bildschirmfotos mit der realen Browser-Endabnahme.
- Schutz: Frisches Bild = PRECHECK_PASS/Exit 2; vollständige App-E2E-, Bedien- und Barrierefreiheitsabnahme bleibt notwendig.
- Regression: Drei isolierte Chromium-Tests; Vorher-Negativtest fehlgeschlagen, nachher lokal bestanden.
- Restrisiko: Ein vollwertiger Chromium-E2E-Gate-Runner muss separat bereitgestellt und real ausgeführt werden.

[2026-11-01] [BRAIN-0044] [STORAGE-GATE-STALE-PASS] [REPRODUCED]
- Beobachtung: Ein Abbruch des Speicherfehler-Gates vor dem ersten Kernel-Zugriff ließ eine alte PASS-Datei stehen.
- Ursache: Der Nachweis wurde erst am Ende des Prüflaufs überschrieben.
- Schutz: Neuer Versuch schreibt sofort RUNNING; nur vollständig abgeschlossene Kernel- und Recovery-Prüfungen dürfen PASS setzen.
- Regression: zwei simulierte Frühabbrüche plus drei vorhandene Speicherfehler-Vertragstests in quality.yml; keine reale Linux-Neuabnahme.
- Restrisiko: Ist das Evidence-Verzeichnis bereits vor dem ersten Schreiben nicht beschreibbar, kann der alte Dateistand nicht überschrieben werden; ein solcher Schreibfehler beendet den Prüflauf.

[2026-11-01] [BRAIN-0040] [ANDROID-DATA-ISOLATION] [REPRODUCED]
- Ursache: Fehler von pm clear, logcat -c oder force-stop konnten veraltete Gerätedaten im neuen Test belassen.
- Schutz: Jeder Fehler blockiert Gate 06; vier neue Negativfälle aus PR #121. Keine echte Android-Abnahme.

[2026-11-01] [BRAIN-0041] [8H-STALE-PASS] [REPRODUCED]
- Ursache: Alter PASS blieb bis zur ersten Zwischenmeldung eines neuen Dauertests bestehen.
- Schutz: Sofort RUNNING/PRECHECK_RUNNING schreiben; zwei Startabbruchtests aus PR #122. Kein echter achtstündiger Lauf.

[2026-11-01] [BRAIN-0042] [CHROMIUM-STALE-PASS] [REPRODUCED]
- Ursache: Früher Browserabbruch konnte alten PASS-Nachweis erhalten.
- Schutz: Vor Prozessstart BLOCKED schreiben; Screenshot- und Startabbruchtests aus PR #123. Keine reale Browserabnahme.

[2026-11-01] [BRAIN-0043] [MICROPHONE-STALE-PASS] [REPRODUCED]
- Ursache: Import- oder Hardwarefehler vor der Abschlussmeldung konnte alten PASS erhalten.
- Schutz: Vor Modulimporten BLOCKED schreiben; zwei Negativtests aus PR #124. Keine reale Mikrofonabnahme.

[2026-10-31] [BRAIN-0039] [ANDROID-GATE-EVIDENCE] [REPRODUCED]
- Beobachtung: Bei einem Abbruch vor `save()` konnte die vorherige Android-Gate-Datei weiter `PASS` anzeigen.
- Ursache: Vor dem ersten ADB-Aufruf wurde der vorherige Nachweis nicht entwertet; Timeout/Fehler beim Geräteabruf waren nicht abgefangen.
- Schutzregel: Jeder neue Gate-Lauf schreibt zuerst `BLOCKED`; fehlerhafte ADB-Geräteauflistung führt zu `BLOCKED`, niemals zu einer Übernahme alter Evidence.
- Regression: drei simulierte Fehlerpfade (Unterbrechung, Timeout, Exit-Code ungleich null); echte Android-Hardware weiterhin ausstehend.
- Betroffene Komponenten: `tools/release_gate/gate_06_android_device.py`, `tests/release_gate/test_android_stale_evidence_gate.py`.
- Release-Gates: 1/7 PASS, NO-GO.

[2026-10-24] [BRAIN-0038] [WORKFLOW-PIN-GUARD] [REPRODUCED]
- Befund: Die Pin-Prüfung übersah `*.yaml` sowie externe `uses:` ohne `@`.
- Ursache: Unvollständige Dateiauswahl und ein Suchmuster, das fehlende Referenzen nicht meldete.
- Schutzregel: Beide Workflow-Endungen prüfen; externe Actions ohne 40-stellige SHA abweisen, lokale `./`-Actions zulassen.
- Regression: drei neue Fälle; GitHub-Qualitätslauf 40083337035 auf Quell-HEAD c60f12ffb02ac0e9c736233e2c2ef96f1ce555 PASS. Dokumentations-Commit separat zu prüfen.
- Release-Gates: unverändert 1/7, NO-GO.

[2026-09-03] [BRAIN-0036] [CI-HARNESS] [BEWIESEN]
- Beobachtung: Firefox, ES-Module und IndexedDB waren im Runner funktionsfähig, während der Acceptance-Harness trotzdem ohne Phase-Ergebnis hing.
- Ursache: Der Fehler lag im eingefrorenen Acceptance-/CI-Harness und nicht im Produktcode; zusätzlich musste der Prozess-Kill-Nachweis so gehärtet werden, dass der Elternprozess einen noch lebenden Worker tatsächlich beendet.
- Lösung: r3-Plan mit korrigiertem Firefox-Harness, lebendem Kill-Worker bis zum Eltern-Kill und strikter Kill-Evidence eingefroren; keinerlei Änderung am Produkt-/Transaktionskern.
- Vorbeugeregel: Ein grüner Browser-/Runtime-Probe beweist nicht automatisch den Acceptance-Bootstrap. Harness-Syntax, Modul-Bootstrap, Worker-Liveness und echte OS-Kill-Vor-/Nachbedingungen müssen separat fail-closed geprüft werden.
- Regressionstest: PRE-AUTOSAVE r3 auf Linux, Windows, macOS und echtem Firefox; jeweils Kill/Recovery + 5.000 Datensätze/Einträge; Evidence-Merge nur bei exakt identischem Plan und Quellen.
- Betroffene Komponenten: `ci/pre_autosave_v0.3.16_r3`, PRE-AUTOSAVE Workflow, Firefox Acceptance Harness, Kill Worker.
- Gültig seit/bis: ab Naqya v0.3.16 PRE-AUTOSAVE r3.
- Evidence: Quell-Head `dfa68c478ea3edd4465760e85013196f619e06d1`, CI-Lauf `33778124686`, Plan-Hash `5d2d4a189bf73b4686e9d4608ef29b95f7aae055bb46299700b99f341da5e747`.

[2026-09-03] [BRAIN-0037] [STATUS-WAHRHEIT] [BEWIESEN]
- Beobachtung: Ein vollständig grünes PRE-AUTOSAVE-Gate kann gleichzeitig mit einem projektweiten Repository-NO-GO bestehen.
- Ursache: PRE-AUTOSAVE ist ein gate-lokaler Teilnachweis; der kanonische 7-Gate-Release-Evaluator bewertet einen größeren Scope.
- Lösung: `PRE-AUTOSAVE PASS` und `SAFE AUTOSAVE implementation allowed` werden getrennt gespeichert; bei Evaluator Exit-Code 2 bleibt Implementierung blockiert.
- Vorbeugeregel: Kein Teil-Gate darf eine globale Freigabe oder eine nachgelagerte Implementierungsfreigabe implizieren, wenn der kanonische Evaluator sie nicht erlaubt.
- Regressionstest: Evidence-Merge führt `tools/release_gate/evaluate_release_gate.py` aus und übernimmt dessen tatsächlichen Status ohne Override.
- Betroffene Komponenten: README/TODO/CHANGELOG/PROJECT_STATUS, PRE-AUTOSAVE Provenance.
- Evidence: `preAutosaveStatus=PASS`, `safeAutosaveImplementationAllowed=false`, `repositoryReleaseStatus=NO-GO`, Evaluator Exit-Code `2`.

[2026-08-28] [BRAIN-0001] [ARCHITEKTUR] [AKTIV]
- Beobachtung: Android, Linux und iOS besitzen stark unterschiedliche Rechte- und Hintergrundmodelle.
- Ursache: Plattformrestriktionen.
- Lösung: Gemeinsamer Kern plus Plattformadapter.
- Vorbeugeregel: Keine plattformspezifische API direkt im Domain-Kern.
- Regressionstest: Import-/Architektur-Layer-Gate.
- Betroffene Komponenten: Plattform, Reminder, Files, Sharing.
- Evidence: V0.1 Architektur.

[2026-08-28] [BRAIN-0002] [DATENSICHERHEIT] [AKTIV]
- Beobachtung: Backup-Erstellung beweist keine Wiederherstellbarkeit.
- Lösung: Jeder Backupmechanismus benötigt Restore-Acceptance.
- Vorbeugeregel: Kein grüner Backupstatus ohne Restore-Test.
- Regressionstest: Backup → Korruption simulieren → Restore → Hashvergleich.
- Evidence: V0.1 Sicherheitsvertrag.

[2026-08-28] [BRAIN-0003] [PRIVACY] [AKTIV]
- Beobachtung: Debugpakete können personenbezogene Inhalte enthalten.
- Lösung: Filter + Vorschau + explizite Versandfreigabe.
- Vorbeugeregel: Default deny für Memo-Inhalt, PIN, Tokens und fremde Pfade.
- Evidence: V0.1 Sicherheitsvertrag.

[2026-08-28] [BRAIN-0004] [PERSISTENZ] [AKTIV]
- Beobachtung: Lose JSON-Dateien würden Konflikt-, Such- und Transaktionslogik unnötig verteilen.
- Lösung: SQLite als kanonischer strukturierter Store; große Assets bleiben Dateien.
- Vorbeugeregel: Kein Modul schreibt strukturierte Produktdaten außerhalb des Repository-Layers.
- Regressionstest: Persistence Contract Suite.
- Evidence: V0.2 ADR-0001.

[2026-08-28] [BRAIN-0005] [KONKURRENZ] [AKTIV]
- Beobachtung: Stilles Überschreiben ist bei parallelen Bearbeitungen gefährlich.
- Lösung: Revision + expected_revision.
- Vorbeugeregel: Bearbeitungs-Use-Cases müssen bekannte Revision mitsenden.
- Regressionstest: REVISION_CONFLICT test.
- Evidence: V0.2 Test Suite.

[2026-08-28] [BRAIN-0006] [BACKUP] [AKTIV]
- Beobachtung: Aktive SQLite-WAL-Dateien dürfen nicht blind kopiert werden.
- Lösung: SQLite Backup API für konsistente Snapshots.
- Vorbeugeregel: Keine naive DB-Dateikopie als grünes Backup.
- Evidence: V0.2 Backup Contract.

[2026-08-28] [BRAIN-0007] [RECOVERY] [AKTIV]
- Beobachtung: Crashs vor COMMIT dürfen keinen Teilzustand hinterlassen.
- Lösung: SQLite-Transaktionen + echte Subprozess-Kill-Acceptance.
- Regressionstest: kill_worker Phasen before_begin/after_begin/after_write_before_commit/after_commit.
- Evidence: V0.3 RECOVERY_ACCEPTANCE_EVIDENCE.

[2026-08-28] [BRAIN-0008] [LOCKING] [AKTIV]
- Beobachtung: Mehrfachinstanzen können denselben Projektordner beschädigen.
- Lösung: exklusiver Projekt-Lock + Single-Writer Queue.
- Regressionstest: second owner rejected.
- Evidence: V0.3.

[2026-08-28] [BRAIN-0009] [FAILURE-INJECTION] [AKTIV]
- Beobachtung: Root-/Container-Umgebungen verfälschen Permission- und Read-only-Tests.
- Lösung: V0.3 prüft deterministische Klassifikation; echte OS-native Injektion wird pro Zielplattform gefahren.
- Vorbeugeregel: keine falsche grüne Plattformbehauptung aus Containerrechten ableiten.

[2026-08-28] [BRAIN-0010] [DOMAIN] [AKTIV]
- Regel: Fachlogik bleibt UI-unabhängig; UI schreibt nie direkt Store.
- Evidence: V0.4 Domain Suite.

[2026-08-28] [BRAIN-0011] [UNDO] [AKTIV]
- Regel: reversible Domainmutation erzeugt persistente Inverse.
- Evidence: V0.4.

[2026-08-28] [BRAIN-0012] [THREADING] [AKTIV]
- Beobachtung: Mutation Queue läuft in Worker-Thread; Standard-SQLite-Connection blockiert Threadwechsel.
- Lösung: Reference-Core Connection mit check_same_thread=False; Single-Writer Queue bleibt alleiniger Mutationspfad.
- Vorbeugeregel: kein paralleler Direktwrite außerhalb Queue.
- Regression: kombinierte V0.2/V0.3/V0.4 Suite.

[2026-08-28] [BRAIN-0012] [PROFILE] [AKTIV]
- Beobachtung: Ein 4-stelliger PIN ist leicht erratbar und darf nicht mit Datenverschlüsselung verwechselt werden.
- Lösung: gesalzener PBKDF2-Hash + klare Produktkennzeichnung „Zugangsbarriere, keine Verschlüsselung“.
- Regressionstest: V0.5 PIN Suite.

[2026-08-28] [BRAIN-0013] [STARTUP] [AKTIV]
- Beobachtung: Betriebssystemname allein beweist keine nutzbare Fähigkeit.
- Lösung: Capability-/Permission-Snapshot pro Start.
- Vorbeugeregel: UI darf Features nur nach Adapterstatus freigeben.

[2026-08-28] [BRAIN-0014] [PORTABILITAET] [AKTIV]
- Beobachtung: sichere Autoreparatur darf keine Rechte umgehen oder externe Pfade still verändern.
- Lösung: Self-Repair nur für kontrollierte lokale Projektstrukturen; alles andere verlangt Nutzeraktion.

[2026-08-28] [BRAIN-0012] [PRESENTATION] [AKTIV]
- Beobachtung: Frühe UI-Service-Kopplung würde Domainlogik duplizieren.
- Lösung: V0.6 Shell bleibt vollständig servicefrei; Schreibbuttons sind wirkungslos/deaktiviert.
- Vorbeugeregel: Presentation importiert keine SQLite-/Domainklassen.
- Regressionstest: `test_no_domain_imports`.
- Evidence: V0.6 Shell Acceptance.

[2026-08-28] [BRAIN-0013] [RESPONSIVE] [AKTIV]
- Beobachtung: Desktop-Sidebars passen nicht sinnvoll auf Smartphones.
- Lösung: Navigation wird Drawer, Kontextpanel wird ausgeblendet/kontextuell nachgelagert.
- Vorbeugeregel: Kernaktionen bleiben ohne horizontalen Seiten-Scroll erreichbar.

[2026-08-28] [BRAIN-0012] [UI-BINDING] [AKTIV]
- Beobachtung: Eine per file:// geöffnete HTML-Shell kann Python-Domainservices nicht sicher erreichen.
- Lösung: lokaler Loopback-Service und Startlauncher.
- Vorbeugeregel: Produktionsnahe UI nie als isolierte HTML-Datei testen, wenn Fachservices benötigt werden.
- Evidence: V0.7 API-E2E.

[2026-08-28] [BRAIN-0013] [SHARING] [AKTIV]
- Beobachtung: Automatischer Mailversand wäre unnötig riskant.
- Lösung: Share-Adapter öffnet Mailclient; Nutzer bestätigt Versand.

[2026-08-28] [BRAIN-0016] [ASSET] [AKTIV]
- Erkenntnis: Große Binärdaten dürfen nicht wie JSON/SQLite-Payload behandelt werden.
- Lösung: Datei-Assets + ID + Manifest + SHA-256.
- Regel: kein finaler Asset-Pfad vor erfolgreichem Temp-/Hash-Schritt.

[2026-08-28] [BRAIN-0017] [QUARANTAENE] [AKTIV]
- Erkenntnis: Beschädigte Assets dürfen den Projektstart nicht blockieren.
- Lösung: erkennen, isolieren, nicht löschen.
- Wirkung: Datenkern bleibt verfügbar.

[2026-08-28] [BRAIN-0018] [QUOTA] [AKTIV]
- Erkenntnis: Audio/PDF kann Backupvolumen unkontrolliert aufblasen.
- Lösung: explizite Asset-Quota und sichtbare Storage-Metrik.

[2026-08-28] [BRAIN-0022] [API-KOMPATIBILITAET] [AKTIV]
- Fehlerbild: Neue Plattform-Probes dürfen bestehende PlatformAdapter-/Factory-Exporte nicht ersetzen.
- Ursache: Paket-__init__ wurde zuerst zu aggressiv überschrieben.
- Reparatur: CapabilityReport, PermissionReport, Adapter und get_platform_adapter erhalten; Probe-API nur ergänzt.
- Regression: vollständige V0.10 Kern-Suite 35/35 PASS.
- Wirkung: Erweiterungen bleiben rückwärtskompatibel.

[2026-08-28] [BRAIN-0023] [AUDIO] [AKTIV]
- Erkenntnis: Erfolgreiche FFmpeg-Signalerzeugung beweist Pipeline, nicht Mikrofonhardware.
- Regel: Aufnahme-Commit-Evidence und Hardware-Capture-Evidence getrennt führen.

[2026-08-28] [BRAIN-0024] [DOKUMENTE] [AKTIV]
- Erkenntnis: Formatunabhängiges Bearbeiten von PDF/DOCX wäre datenriskant.
- Lösung: PDF/DOCX read-only; interner Editor zunächst nur TXT/MD.
- Regel: Formatbewusster Editor vor Schreibfreigabe.

[2026-08-28] [BRAIN-0025] [REVISIONEN] [AKTIV]
- Erkenntnis: Asset-Dateien benötigen eigene Revisionen zusätzlich zum SQLite-Domainjournal.
- Lösung: Snapshot + expected_revision + SHA-256 vor jedem Text-Asset-Edit.

[2026-08-28] [BRAIN-0026] [PACKAGING] [AKTIV]
- Erkenntnis: Buildstruktur ist kein natives Release.
- Regel: Android/iOS erst mit Toolchain- und Device-Evidence auf PASS setzen.

[2026-08-28] [BRAIN-0027] [V0.11-ABSCHLUSS] [AKTIV]
- Befund: Erstes V0.11-Service-E2E deckte fehlende Asset-/Playlist-/Reminder-Initialisierung im Server auf.
- Reparatur: Services explizit nach CoreStore/Queue initialisiert und Linux-Portable neu gebaut.
- Beweis: vollständige Regression 43/43 PASS; Portable frisch entpackt und Health-Endpunkt grün.
- Regel: Service-Abhängigkeiten künftig durch Startup-Smoke in jeder Packaging-Iteration beweisen.

[2026-08-28] [BRAIN-0023] [ASSET-TRANSAKTION] [AKTIV]
- Erkenntnis: Atomarer Datei-Rename allein reicht nicht; Kill zwischen Datei-Commit und Manifest erzeugt sonst Orphans.
- Lösung: Asset-Transaktionsjournal mit Recovery-State-Machine.
- Regression: vier echte Kill-Phasen.

[2026-08-28] [BRAIN-0024] [RELEASE-GATE] [AKTIV]
- Erkenntnis: 89/89 grüne Kern-Tests bedeuten nicht automatisch Produktionsreife.
- Regel: Browser, Mobile, Endurance und Hardware brauchen eigene native Evidence.

[2026-08-28] [BRAIN-0025] [PERFORMANCE] [AKTIV]
- Erkenntnis: 100k-Test bleibt innerhalb der V0.12 Budgets; konkrete Messwerte werden als Evidence gespeichert, nicht als universelles Geräteversprechen.

[2026-08-28] [BRAIN-0023] [RELEASE-GATE] [AKTIV]
- Regel: Nur Evidence-Status PASS darf ein Release-Gate schließen. PRECHECK/BLOCKED/CONTRACT_ONLY zählen nicht.
- Umsetzung: 7/7-GO-Evaluator ist alleinige Freigabequelle.

[2026-08-28] [BRAIN-0024] [STORAGE-NATIVE] [AKTIV]
- Native Linux-Signale erfolgreich bewiesen: /dev/full liefert ENOSPC (28), /sys liefert EROFS (30).
- Zusammen mit der V0.12 Recovery-Matrix ist Storage-Failure Gate 05 geschlossen.

[2026-08-28] [BRAIN-0025] [MOBILE-RELEASE] [AKTIV]
- Kritischer Befund: Android BUILD_STRUCTURE_ONLY und iOS BUILD_CONCEPT_ONLY sind keine testbaren Produkt-Releases.
- Konsequenz: Für ein plattformübergreifendes V1.0 reicht Device-Evidence allein nicht; echte mobile Release-Artefakte sind Voraussetzung.

[2026-08-28] [BRAIN-0028] [MOBILE-RUNTIME] [AKTIV]
- Entscheidung: Variante 2 = Multi-Platform V1.0, keine Linux-only-Abkürzung.
- Lösung: Android/iOS erhalten echte Produktlaufzeitquellen statt Packaging-Platzhalter.
- Regel: Feature-Freeze darf nur für Plattform-Parität geöffnet werden.

[2026-08-28] [BRAIN-0029] [CROSS-RUNTIME-DRIFT] [AKTIV]
- Risiko: Python/SQLite und Mobile/IndexedDB sind zwei Implementierungen desselben Fachvertrags.
- Schutz: `test_cross_runtime_parity.py` ist Pflicht-Gate bei jeder Änderung an gemeinsamem Fachverhalten.
- Wirkung: Revisions-, Memo-, Todo-, Kalender- und Farblogik können nicht unbemerkt auseinanderlaufen.

[2026-08-28] [BRAIN-0030] [MOBILE-PIN] [AKTIV]
- Regel: Ein persistierter "unlocked" Zustand ist unzulässig.
- Umsetzung: PBKDF2-SHA256 + Salt; bei jedem nativen App-Prozess ist eine neue PIN-Prüfung nötig.
- Klarstellung: PIN ist keine Verschlüsselung.

[2026-08-28] [BRAIN-0031] [DEVICE-EVIDENCE] [AKTIV]
- Erkenntnis: Build-Erfolg allein beweist weder Mikrofon noch Reminder noch Lifecycle-Persistenz.
- Lösung: eingebauter `run`/`verify` Device-Acceptance-Modus mit echter Audioaufnahme, Alarm/Notification und Relaunch-Persistenz.
- Release-Regel: Gate 06/07 bleibt BLOCKED ohne physisches Gerät.

[2026-08-28] [BRAIN-0032] [MOBILE-BACKUP] [P0-OFFEN]
- Risiko: vier strukturierte IndexedDB-Backups sind noch keine vier vollständigen Binär-Asset-Kopien.
- Regel: Dieser Unterschied muss vor Multi-Platform V1.0 entweder technisch geschlossen oder im Releasevertrag bewusst neu definiert werden.

[2026-08-28] [BRAIN-0023] [MOBILE-BACKUP] [BEWIESEN]
- Vier vollständige mobile Backupgenerationen einschließlich Binär-Assets.
- SHA-256-Prüfung und Restore im Mobile-Core-Test bewiesen.
- Geräte-Storage-Quota bleibt Teil echter Android/iOS-Acceptance.

[2026-08-28] [BRAIN-0024] [RELEASE-PACKAGING] [AKTIV]
- Source-Paket, nativer Build und Geräte-Evidence sind getrennte Freigabestufen.
- V1.0-Promotion ausschließlich über den 7/7-Release-Evaluator.

[2026-08-28] [BRAIN-0025] [STARTUP-PORT] [BEWIESEN]
- Realer Linux-Start zeigte `Errno 98: Address already in use`.
- Ursache: Launcher startete Server blind auf festem Port 8765.
- Regel: Portprüfung muss VOR Backend-/DB-Initialisierung erfolgen.
- Fremde Prozesse werden niemals automatisch beendet.
- Gleiche gesunde Appinstanz darf wiederverwendet werden; sonst wird ein freier Ersatzport gewählt.
- Die gewählte Entscheidung wird unter `runtime/startup/LAST_START_PORT.json` protokolliert.

[2026-08-28] [BRAIN-0026] [VERSION-SSOT] [BEWIESEN]
- Reale Linux-Screenshots zeigten gleichzeitig 0.8.0, V0.12 und V0.12.2.
- Regel: Keine sichtbare Versionsnummer darf im UI hardcodiert werden.
- Quelle: registry/VERSION.json → server APP_VERSION → /api/state → UI-Bindings.

[2026-08-28] [BRAIN-0027] [STATUS-WAHRHEIT] [BEWIESEN]
- Statisches `Recovery aktiv` ist ohne vorhandene Backupgeneration irreführend.
- Regel: Release-Statuskacheln zeigen nur messbaren Zustand.

[2026-08-28] [BRAIN-0028] [DESKTOP-DATEIWAHL] [BEWIESEN]
- Manueller `/home/...`-Pfad ist kein laiengerechter Primärworkflow.
- Lösung: Browser-Dateiauswahl → gestreamtes Temp-Upload → AssetManager → Hash/Commit.
- Manueller Pfad bleibt ausschließlich als Profi-Fallback erhalten.

[2026-08-28] [BRAIN-0029] [VISUAL-PROPORTIONS] [BEWIESEN]
- Entwicklungs-Evidence aus realen Linux-Screenshots: Navigation, Status- und Zoomflächen müssen bei 100–200 % ihre Containergrenzen respektieren.
- Umsetzung: minmax(0,1fr), min-width:0, overflow-wrap, adaptive Zoom-Tiers und responsive Topbar-Platzierung.
- Regel: Vergrößerung ordnet Module neu; sie darf nicht bloß Inhalt über den Rand skalieren.

[2026-08-28] [BRAIN-0030] [INPUT-CONTRAST] [BEWIESEN]
- Eingabefelder erhalten eine eigenständige warme Kontrastfarbe (#ff9a4a), helle Placeholder und deutlich sichtbaren Fokus.
- Wirkung: Eingabebereiche bleiben gegenüber Neon-Türkis/Lila/Gelb visuell eindeutig.

[2026-08-28] [BRAIN-0031] [DISPLAY-CONTROLS] [BEWIESEN]
- Theme, Schrift und Arbeitsbereich-Zoom sind globale Bedienhilfen und gehören in den dauerhaft sichtbaren Dashboard-Kopf.
- Profilpersistenz wird für Theme und Schrift über SettingsService genutzt; Bereichszoom bleibt lokale Darstellungspräferenz.

[2026-08-28] [BRAIN-0032] [UI-KOMPLEXITAET] [BEWIESEN]
- Wiederholte Versions-, Status- und Darstellungsinformationen erhöhen kognitive Last ohne Mehrwert.
- Regel: dieselbe globale Information nur dort zeigen, wo sie für die Entscheidung gebraucht wird.
- V0.12.2.3: eine sichtbare Version, drei Statuskacheln, vier Dashboardkarten.

[2026-08-28] [BRAIN-0033] [INPUT-GUIDANCE] [BEWIESEN]
- Leere Felder benötigen Beispiele, aber Beispiele dürfen niemals Nutzerdaten vortäuschen.
- Lösung: Placeholder/Hinweise als optionale Vorgaben; keine automatische Übernahme außer ausdrücklich sichtbaren Defaults.
- Datum/Select/Checkbox erhalten Hilfetext, weil native Placeholder dort unzuverlässig oder unmöglich sind.

[2026-08-28] [BRAIN-0034] [INPUT-FARBE] [BEWIESEN]
- Eingabefelder dürfen nicht mit Marken-/Statusfarben konkurrieren.
- V0.12.2.3 verwendet neutrales Silber/Graphit (#b7c1cc / #f4f7fb) und reserviert Türkis/Lila/Gelb für Marke, Orientierung und Status.

[2026-08-28] [BRAIN-0035] [ZOOM-LAYOUT] [AKTIV]
- Bis 200 % darf Vergrößerung nicht durch Überdecken erkauft werden.
- Priorität: Neuordnung → Zusatzinfo ausblenden → Scrollen innerhalb des Inhaltsbereichs; niemals primäre Bedienung überdecken.

[2026-11-01] [BRAIN-0044] [RUNTIME-SAFETY] [GEPRUEFT]
- Ursache: UI-Pfade wurden ungeprüft angehängt; Sicherungsstatus zählte nur Dateinamen.
- Schutz: aufgelöste UI-Grenze, bekannte Backupformate, aktuelle Hash-/SQLite-Prüfung und vollständige Restoremetadaten.
- Regression: tests/startup/test_runtime_safety.py (11 Tests).
- Bedienbefund: feste Kopfzeilenhöhe überdeckte bei 800x600 die Schriftsteuerung; natürlicher vertikaler Dokumentfluss bis 900px behebt den belegten Fehler.
- Browserregression: tests/ui_consistency/runtime_safety_browser.cjs; keine kanonischen Release-Gates hochgestuft.

[2026-11-01] [BRAIN-0045] [READ-ONLY-BACKUP-STATUS] [GEPRUEFT]
- Ursache: sqlite3.connect ohne read-only kann beim Schließen WAL in eine Sicherungs-DB übertragen und Sidecars entfernen.
- Schutz: Statuspfad liest nur über mode=ro&immutable=1; vorhandene/auftauchende Journaldateien sperren READY; Hash vor/nach Prüfung. Medienhashprüfung erhalten, Restorepfade unverändert.
- Regression: tests/startup/test_runtime_safety.py, 15/15 bestanden, beide Sicherungstypen und Dateibaum-/Zeitstempelvergleich.
