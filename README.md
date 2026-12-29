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

## Gate 06 · APK-Identität und Signatur (29.12.2026, PR #140)

Vor Installation **beider** APKs müssen Android SDK `apksigner` und `apkanalyzer` im PATH verfügbar sein. Prüfen: SHA-256, gültige und voneinander getrennte Signaturzertifikate, Paket/V0.12.2, Debug- bzw. Non-Debuggable-Flag. Prüfe nach jeder Installation den tatsächlichen einzelnen base.apk-Inhalt via privatem temporärem ADB-Pull. Falsche oder fehlende Angaben blockieren Gate 06; eine positive numerische PID ist Pflicht. Signaturgültigkeit ist keine unabhängige Vertrauensprüfung des Herausgebers; keine Signaturschlüssel werden gespeichert. Geräteaktionen nur auf einem ausdrücklich isolierten Abnahmegerät, da die vorhandene Prüffolge App-Daten zurücksetzt. Synthetische Prüfungen (24 Android, 26 Evidence, 3 Preflight) erfolgreich; echte Geräteabnahme und CI separat, Release weiterhin NO-GO.

## 🔐 Android Gate 06 – Installationsmeldung verbindlich prüfen (02.11.2026)

**PR #140:** Sowohl Debug- als auch signierte Release-APK müssen bei `adb install -r` Rückgabecode 0 **und** eine abschließende `Success`-Zeile liefern. `Failure` trotz Exitcode 0 führt zu `BLOCKED` (`ACCEPTANCE_APK_INSTALL_FAILED` bzw. `RELEASE_APK_INSTALL_FAILED`), bevor die jeweilige Paketabfrage beginnt. Zwei synthetische Negativtests ergänzt; echte Android-Abnahme weiterhin offen (1/7 reale Gates, NO-GO).

## 🔐 Android Gate 06 – Debug-Paketabfrage sicher prüfen (02.11.2026)

**PR #140:** Die erste `adb shell dumpsys package`-Abfrage muss Rückgabecode 0 liefern. Selbst eine scheinbar korrekte `versionName=0.12.2`-Teil-Ausgabe bei ADB-Fehler führt zu `BLOCKED` (`ACCEPTANCE_METADATA_QUERY_FAILED`), bevor Logcat- oder Release-Nachweise ausgewertet werden. Ein synthetischer Negativtest ist ergänzt; reale Android-Abnahme bleibt offen (1/7 reale Gates, NO-GO).

## 🔐 Android Gate 06 – signierte Release-Nachweise (02.11.2026)

**PR #140:** Nach Installation der signierten APK dürfen weder eine fehlgeschlagene `dumpsys package`-Abfrage mit scheinbar korrekter Versionsausgabe noch eine fehlgeschlagene `pidof`-Abfrage mit scheinbarer Prozessnummer als PASS zählen. Beide Abfragen verlangen Rückgabecode 0; Fehler führen zu `BLOCKED` mit eindeutiger Fehlerklasse und betroffenem Schritt. Zwei simulierte Negativtests wurden ergänzt; die GitHub-Qualitätsprüfung ist im PR nachgewiesen. **Keine reale Android-Abnahme, Gate 06 BLOCKED, Release NO-GO (1/7).**

## 🔐 Android-Gate 06 – ADB-Abbruch sicher dokumentieren (02.11.2026)

**ADB-Logcat-Nachweis (PR #140, 02.11.2026):** Ein `logcat -d`-Befehl mit Fehlercode darf selbst dann keinen Android-PASS belegen, wenn seine unvollständige Ausgabe `PASS` enthält. Beide Log-Lesephasen (Start und Persistenzprüfung) blockieren mit `LOGCAT_READ_FAILED`, ohne signierte Release-APK zu installieren. Zwei simulierte Negativfälle; reale Android-Abnahme und Freigabe bleiben ausstehend. GitHub Quality auf Quell-HEAD `2f939501` bestanden ([Lauf 41454237043](https://github.com/provoware/naqya-memo/actions/runs/41454237043)); der abschließende Dokumentations-HEAD ist erneut zu prüfen.

**Debug-APK-Isolation (PR #140):** Vor der signierten Release-Abnahme muss die vorherige Debug-/Abnahme-APK nachweislich entfernt werden. Gate 06 prüft den ADB-Exitcode **und** die Erfolgsmeldung `Success`. Bei fehlgeschlagener Entfernung: `BLOCKED`, `failure_class=DEBUG_APK_UNINSTALL_FAILED`, `failed_step=uninstall`, **keine Release-Installation**. Zwei synthetische Negativfälle decken Fehlercode und widersprüchliche Erfolgsmeldung ab. Ein echter Geräte-PASS wird dadurch nicht ersetzt.

**Zusätzlicher Geräte-Metadatenschutz (PR #140):** Eine leere, ungültige oder fehlgeschlagene Android-SDK-Abfrage blockiert die Abnahme vor der APK-Installation. Ohne verlässliche SDK-Version darf die Benachrichtigungsberechtigung nicht stillschweigend ausgelassen werden. Drei synthetische Negativfälle sind ergänzt; die GitHub-Quality-Prüfung am Patch-Commit war erfolgreich ([Lauf 41407190034](https://github.com/provoware/naqya-memo/actions/runs/41407190034)). Die reale Geräteabnahme bleibt ausstehend.

Beim echten Android-Gerätetest werden Zeitüberschreitungen und Betriebssystemfehler **aller ADB-Einzelschritte** kontrolliert als `BLOCKED` protokolliert (`failure_class: TIMEOUT/COMMAND_ERROR`, `failed_step`). Der bisherige, unbehandelte Python-Abbruch wird verhindert. Es gibt **keine automatische Wiederholung** von Installations-, Lösch- oder Gerätebefehlen. Drei neue synthetische Negativtests und die GitHub-Qualitätsprüfung für PR #140 sind bestanden. Das ersetzt keine reale Android-Abnahme; Gate 06 bleibt BLOCKED, Gesamtfreigabe NO-GO (1/7).



## 🔒 Gate-Vorprüfung ohne Datenänderung · 02.11.2026
`./RUN_GATE_PREFLIGHT.sh` prüft ausschließlich die **Voraussetzungen** der sechs offenen Gates 01, 02, 03, 04, 06 und 07. `--json` liefert einen maschinenlesbaren Bericht, `--gate 02` prüft gezielt ein Gate. Die Vorprüfung **startet weder Browser-Gates noch ADB/Xcode noch den 8-Stunden-Lauf** und verändert keine kanonischen Gate-Dateien, keine Android-App-Daten und keine Nutzerdaten. `FOUND` bedeutet nur: benötigte Werkzeuge/Pfade sind auffindbar, **niemals realer PASS**. Echte Gate-Abnahmen müssen separat auf geeigneter Hardware mit den ausgewiesenen Befehlen ausgeführt werden. Für Browser-Gates ist die vorhandene Playwright-Bedienungsprüfung erforderlich; bloßes Bildschirmfoto oder Versionsabfrage reichen nicht. iOS benötigt macOS/Xcode und das reale iPhone X. Reale Gates bleiben 1/7, Release NO-GO. Die Nutzer-Endabnahme folgt erst nach technischer Gesamtabnahme, als ausnahmslos letzter Projektschritt.


### 🔒 Release-Evidence-Pfadschutz – Entwurf vom 02.11.2026
Der kanonische Prüfer soll nicht nur direkte symbolische Links auf Gate-Dateien, sondern auch Links in deren Elternordnern ablehnen. Dadurch kann eine umgeleitete Evidence-Ablage nicht als PASS gelesen werden. Zwei synthetische Regressionstests prüfen die Umleitung; echte Geräte- und Browserabnahmen bleiben offen. Dieser Schutz ist bis zur Integration des separaten PRs **nicht auf main aktiv**. Release weiterhin **NO-GO (1/7)**.

## ⏱️ Timeout und sichere Wiederaufnahme

Der [PROVOWARE-Zeitbudgetstandard](docs/PROVOWARE_TIMEOUT_STANDARD.md) unterscheidet kurze CI-Prüfungen, langen Gerätetest und aktive Benutzervorgänge. Nach echtem Stillstand nur den eigenen Vorgang kontrolliert behandeln, Originaldaten behalten und Fehler statt Scheinerfolg melden. Der Release-Freeze bleibt unverändert; Runtime-Watchdogs sind gesondert zu prüfen.

### 2026-11-01 · iPhone-X-Gate 07: Konsolen-PASS nur mit Fachnachweisen (Entwurfs-PR)
Der iOS-Gerätelauf akzeptiert `PASS` nur mit positivem Audioumfang, SHA-256-Format, Memo/To-do/Termin-Zählern, iOS-Brückenkennung und Integritätsstatus. Der zweite Lauf muss Memo- und Audio-Persistenz bestätigen. Dies sind synthetisch testbare Mindestbedingungen, **kein Ersatz für eine reale iPhone-X-Abnahme**. Release bleibt NO-GO bis 7/7 reale Gates bestanden sind.

### Gate 06: Android-PASS nur mit Geraete-Pruefstruktur (konsolidierte Integration, 01.11.2026)

Der kanonische Evaluator verwirft einen blossen oder unvollstaendigen GATE_06_ANDROID_DEVICE=PASS-Eintrag als INVALID_EVIDENCE. Pflicht sind u. a. genau ein zum Serienwert passendes Geraet, erfolgreiche Debug-run-/verify-Ergebnisse, der Erinnerungsnachweis sowie Version und Prozess der installierten Release-APK. Die Pruefung validiert nur die Struktur der JSON-Datei, nicht die Echtheit eines Geraets oder einer APK. Echte Android-Abnahme steht aus; Release bleibt 1/7, NO-GO.

## 🔐 Gate 04 – Mikrofon-Nachweis absichern (01.11.2026, konsolidierte Integration)

Ein bloßer JSON-Eintrag `status=PASS` reicht für die reale Mikrofonprüfung nicht mehr: Der gemeinsame Release-Evaluator verlangt nun eine Aufnahmedauer von mindestens zwei Sekunden, eine positive Dateigröße, eine Asset-ID und einen SHA-256-Wert. Sechs synthetische Regressionen prüfen die Schutzregel; sie sind **keine** echte Mikrofonabnahme. Der reale Release-Stand bleibt **1/7, NO-GO**. Der Patch ist nur zur Prüfung vorgeschlagen und nicht nach `main` übernommen.

### 🔐 Gate 05: unvollständige Erfolgsnachweise abweisen · 01.11.2026 (konsolidierte Integration)
Der Release-Evaluator akzeptiert ein `PASS` für Linux-Speicherfehler nur noch, wenn beide Kernel-Fehlerproben (`ENOSPC` und ein zulässiger Nur-Lese-/Rechtefehler) sowie die erfolgreiche Anwendungs-Wiederherstellungsmatrix im Nachweis enthalten sind. Ein bloßes `{"status":"PASS"}` zählt als `INVALID_EVIDENCE`. Die bisherige kanonische Gate-05-Datei erfüllt diese Struktur. Dies prüft die **Vollständigkeit**, nicht die Echtheit der Hardwareprüfung; echte Release-Gates bleiben **1/7 PASS · NO-GO**. Neue Negativtests sind im vorhandenen Qualitätsworkflow eingebunden.


### 🔐 Firefox-Gate 03: veraltete PASS-Evidence bei neuem Prüflauf sperren · 01.11.2026

Der Firefox-Prüfer setzt die kanonische Gate-Datei **vor der Programmerkennung und Versionsabfrage** auf `BLOCKED`. Ein Abbruch kann dadurch keinen früheren `PASS` als neuen Prüfnachweis stehen lassen. Drei isolierte Regressionstests prüfen Unterbrechungen und fehlendes Firefox. **Keine reale Firefox-Endabnahme; 1/7 reale Gates, NO-GO.** Änderung als isolierter Konfliktaufgelöste Integration.




## 🔐 Chromium-Gate: Bildschirmfoto ist keine Endabnahme · 01.11.2026

Ein erfolgreiches frisches Chromium-Bildschirmfoto beweist nur, dass der Browser ein Bild erzeugen konnte. Es prüft weder Memo-Bedienung noch Tastatur, Barrierefreiheit oder Wiederherstellung. Gate 02 meldet deshalb für einen reinen Bildnachweis jetzt `PRECHECK_PASS` (Exit-Code 2), **niemals `PASS`**. Die bestehende Bilddatei wird weiterhin nur bei erfolgreicher neuer Aufnahme ersetzt. Drei isolierte Regressionstests prüfen Abbruch, veraltetes Bild und frisches Bild; eine echte Chromium-Endabnahme bleibt offen. Release unverändert **1/7 reale Gates · NO-GO**.



## Speicher-Gate: alte PASS-Nachweise bei neuem Prüflauf entwerten · 01.11.2026

Gate 05 schreibt vor dem ersten Kernel-Zugriff `RUNNING` in seine kanonische Nachweisdatei. Ein unterbrochener erneuter Prüflauf kann deshalb keinen alten Erfolg als aktuellen Prüfstand stehen lassen. Zwei isolierte Abbruchtests und die drei vorhandenen Speicherfehler-Vertragstests werden im Qualitätsworkflow ausgeführt. Diese Quellprüfung ersetzt keine neue reale Linux-Speicherfehlerabnahme; Release bleibt NO-GO, bisher 1/7 reale Gates PASS.

## Sicherheits- und Bedienkorrektur - 01.11.2026

- Statische Dateien bleiben nach URL-Dekodierung und Auflösen von Verknüpfungen im Oberflächenordner; GET und HEAD sperren Ausbruchsversuche mit HTTP 403.
- Der Sicherungsstatus zählt nur aktuell geprüfte Generationen. Datenbanksicherungen und vollständige Projektsicherungen werden getrennt bezeichnet; beschädigte Generationen erzeugen eine sichtbare Warnung.
- Kleine Fenster ordnen den Kopfbereich bei hoher Vergrößerung untereinander an. Die Schnellstartleiste überdeckt die Schriftsteuerung nicht mehr.
- Beschriftungen verwenden Übersicht, Aufgaben, Rückgängig, Wiederholen und Farbschema; Android-/iOS-Webdateien sind synchronisiert.
- Prüfung: 15 Sicherheitsfälle, 14 Wiederherstellungsfälle, 5 Persistenzfälle, 20 bestehende Oberflächenverträge und echte Chromium-Memoabläufe bei 800 x 600 / 100, 150, 200 Prozent bestanden.
- Keine reale Kubuntu-/Hardwarefreigabe: kanonische Release-Gates unverändert 1/7, NO-GO. Details: [Prüfbericht](docs/QA_RUNTIME_UI_20261101.md).


### 🔐 Konsolidierte Sicherheitskorrekturen · 01.11.2026 (historischer Integrationsvermerk)

Die vier bereits einzeln geprüften PR-Entwürfe [#121](https://github.com/provoware/naqya-memo/pull/121), [#122](https://github.com/provoware/naqya-memo/pull/122), [#123](https://github.com/provoware/naqya-memo/pull/123) und [#124](https://github.com/provoware/naqya-memo/pull/124) werden auf dem gemeinsamen `main`-Ausgangsstand `5bbcfd9a` zusammengeführt. Jeder Schutz entwertet einen alten Erfolgseintrag vor dem neuen Prüflauf; die Android-Prüfung sperrt fehlgeschlagene Rücksetzungen von App-Daten und Geräteprotokollen. Der Qualitätsworkflow enthält alle zugehörigen Negativtests.

> [!WARNING]
> **Keine reale Hardware- oder Browserfreigabe:** 1 von 7 echten Release-Gates ist bestanden; **NO-GO**, Feature-Freeze und [Versionsherkunft #110](https://github.com/provoware/naqya-memo/issues/110) bleiben unverändert. Gemeinsame CI muss auf dem endgültigen Integrations-HEAD erfolgreich sein. Ein PR-Entwurf wird dadurch nicht automatisch zum Release.


### 🔐 Android-Gate: alte PASS-Evidence bei neuem Prüflauf entwerten · 31.10.2026
Der Android-Geräteprüfer setzt den Nachweis **vor dem ersten ADB-Aufruf** auf `BLOCKED`. Auch ein Abbruch, eine Zeitüberschreitung oder ein fehlerhafter Geräteabruf darf keinen alten PASS-Nachweis stehen lassen. Drei simulierte Regressionstests sind in der Qualitätsprüfung eingebunden; **keine echte Android-Geräteabnahme**, weiterhin **1/7 reale Gates · NO-GO**. Änderung nur als isolierter PR-Entwurf.


### 🔐 Release-Evidence-Identität · 25.10.2026 (PR-Prüfung ausstehend)
Der Release-Evaluator und die Statuskonsolidierung verwenden nun ausschließlich exakt benannte Gate-Dateien, prüfen Gate-Identität/JSON-Typ und verwerfen als PASS umetikettierte Kurztests. Ungültige oder verknüpfte Evidence bleibt `INVALID_EVIDENCE` statt GO. Synthetische Regressionstests prüfen nur diese Schutzlogik, **keine** reale Hardware. Die kanonischen realen Gates bleiben **1/7 PASS · NO-GO**; Die erste GitHub-CI nach Importkorrektur bestand auf Code-HEAD `25aef6bb` (Lauf `40148667614`); die abschließende Dokumentations-/Grenzfallergänzung wird erneut geprüft.



### 🔐 Erweiterter Actions-Pin-Schutz · 24.10.2026 (PR #111)
Die Prüfung erfasst jetzt auch `.yaml` und lehnt externe `uses:` ohne unveränderlichen 40-stelligen Commit-Verweis ab. Drei neue Regressionstests ergänzen die fünf vorhandenen. Quelländerung auf HEAD `c60f12ffbcb02ac0e9c736233e2c2ef96f1ce555` im GitHub-Qualitätslauf `40083337035` **PASS**; der neueste PR-HEAD ist vor Merge erneut zu prüfen. Reale Gates unverändert **1/7, NO-GO**.

### 🔐 Release-Gate-Sicherheitskorrektur · 24.10.2026 (GitHub-Prüfung PASS auf Prüf-Head)
Die Kontrolle unveränderlich gepinnter GitHub-Actions-Verweise wurde durch einen falsch maskierten regulären Ausdruck bisher nicht wirksam ausgeführt. Der Entwicklungszweig `fix/release-gate-workflow-pin-guard-20261024` korrigiert die Erkennung von `uses:` (auch Listen- und Anführungszeichenformen) und ergänzt fünf Regressionstests. **GitHub-Qualitätslauf 40036550235: PASS (Prüf-Head `27f1c9319c7f2830444e084e86f8ce9ec7693071`); reale Release-Gates bleiben 1/7 PASS, NO-GO.**


---

# 📚 HISTORISCHE EVIDENCE · NAQYA v0.3.16 · PRE-AUTOSAVE R3

> **PR:** #102  
> **Bewiesener Quell-Head:** `dfa68c478ea3edd4465760e85013196f619e06d1`  
> **Verbindlicher CI-Lauf:** `33778124686`  
> **Linux / Windows / macOS / Firefox:** 🟢 **4/4 PASS**  
> **Evidence-Merge:** 🟢 **PASS**  
> **Plan:** `NAQYA-PRE-AUTOSAVE-ACCEPTANCE-v0.3.16-r3`  
> **Plan-Hash:** `5d2d4a189bf73b4686e9d4608ef29b95f7aae055bb46299700b99f341da5e747`  
> **Acceptance-Kit SHA-256:** `36add593789e25dc3ea9406371f7fdb6ac473cdd795ab02df26dec09dc108752`  
> **Kanonischer Repository-Evaluator:** 🔴 **NO-GO**, Exit-Code `2`  
> **SAFE AUTOSAVE:** 🔒 **weiterhin nicht zur Implementierung freigegeben**

`PRE-AUTOSAVE PASS` beweist ausschließlich die lokale Voraussetzung des Naqya-v0.3.16-Pfads. Die projektweite Freigabe bleibt allein Sache von `tools/release_gate/evaluate_release_gate.py`; dessen aktueller Zustand ist weiterhin `NO-GO` bei 1/7 realen Release-Gates. Der Dokumentationsstand wird deshalb nicht als V1.0-/Release-GO und nicht als SAFE-AUTOSAVE-Implementierungsfreigabe ausgelegt.

---

# 🧷 GITHUB FULL-TREE BACKUP-ZUSTAND

> **Repository:** `provoware/naqya-memo`  
> **Projektstand:** `0.12.2.3-UI-SIMPLIFICATION-INPUT-GUIDANCE`  
> **Historischer 0.5.1-E7-Stand:** `backup/pre-v0.12.2.3-20260829` → `334dd292…`  
> **Stand direkt nach PR #54:** `backup/pre-full-tree-v0.12.2.3-20260829` → `a2e4767…`  
> **Vollständiger Projektbaum:** `sync/v0.12.2.3-full-tree-20260829`  
> **Main-Push:** **NEIN**  
> **Force-Push:** **NEIN**  
> **Release:** 🔴 `NO-GO` · **1/7 reale Gates**

Dieser Branch ist der vollständige, isolierte GitHub-Backup-/Reviewstand von V0.12.2.3. `main` wird erst nach Hash-, Datei- und Architekturaudit weiter verändert.

---


# 🧩 **V0.12.2.3 – UI SIMPLIFICATION & INPUT GUIDANCE**
> **Feature-Freeze:** 🔒 aktiv  
> **Eingabefarbe:** 🟢 neutrales Silber/Graphit – bewusst außerhalb Türkis/Lila/Gelb  
> **Optionale Feldvorgaben:** 🟢 für alle benutzbaren Feldkategorien  
> **Versionsinfo:** 🟢 genau **1 sichtbare Stelle** (`TOOL-INFO`)  
> **Statuskacheln:** 4 → **3**  
> **Dashboardkarten:** 6 → **4**  
> **Darstellung:** 🟢 oben im Dashboard, hervorgehoben  
> **Navigation:** 🟢 Größen-/Überlaufregeln optimiert  
> **Schrift:** 80–200 %  
> **Arbeitsbereich:** 80–200 % mit adaptiver Neuanordnung  
> **gezielte Regression:** 🟢 **57/57 PASS**  
> **echtes Browser-Visual-Gate:** 🟡 BLOCKED im Build-Runner; Zielrechner-Runner enthalten  
> **Release:** 🔴 NO-GO · weiterhin **1/7 reale Gates**

**Leitlinie:** weniger doppelte Information, klare Eingaben, keine Überdeckung durch Zoom.

---

# 🎛️ **V0.12.2.2 – RELEASE UI CONSISTENCY**
> **Feature-Freeze:** 🔒 aktiv  
> **UI-/Service-Zieltests:** 🟢 **53/53 PASS**  
> **Versions-Single-Source:** 🟢  
> **Eingabefeld-Kontrast:** 🟢  
> **linke Navigation:** 🟢 Größen-/Überlaufvertrag gehärtet  
> **Darstellung:** 🟢 oben im Dashboard hervorgehoben  
> **Schrift:** 80–200 % · persistent  
> **Arbeitsbereich:** 80–200 % · adaptive Layout-Tiers  
> **Browser-Screenshot-Gate:** 🟡 BLOCKED im Build-Runner – realer Linux-Lauf erforderlich  
> **Release:** 🔴 NO-GO · unverändert **1/7 reale Gates**

**Wichtig:** Diese Iteration ist ausschließlich Release-UI-Härtung. Keine neue Produktfunktion wurde aufgenommen.

---
# 🛠️ **V0.12.2.1 STARTUP PORT GUARD**
> **Release-Freeze:** 🔒 unverändert  
> **Release-Status:** 🔴 NO-GO / 1 von 7 reale Gates  
> **Behobener Fehler:** `OSError: [Errno 98] Address already in use` beim Linux-Start  
> **Neue Startregel:** belegten Port niemals automatisch beenden; gleiche laufende Instanz wiederverwenden oder sicheren freien Ersatzport wählen.

## Start
```bash
./STARTEN_LINUX.sh
```

Bei belegtem Standardport `8765` wird automatisch ein freier Port bis `8795` gewählt.  
Wer einen Port strikt erzwingen will:
```bash
PROVOWARE_PORT=8765 PROVOWARE_PORT_STRICT=1 ./STARTEN_LINUX.sh
```

Sofortiger Workaround für die ältere V0.12.2:
```bash
PROVOWARE_PORT=8766 ./STARTEN_LINUX.sh
```

---
# 📱 **OI - PROVOWARE - IO · V0.12.2**
## **MOBILE RUNTIME COMPLETION · VARIANTE 2**

> **Strategie:** Multi-Platform V1.0 bleibt das Ziel.  
> **Feature Freeze:** 🔒 AKTIV – Ausnahme ausschließlich für Android/iOS-Parität.  
> **Mobile Runtime Source:** 🟢 **PASS**  
> **Cross-Runtime-Parität Python ↔ Mobile:** 🟢 **PASS**  
> **Desktop-Regressions-Sanity:** 🟢 **78/78 PASS**  
> **Android:** 🟢 Runtime-Quellcode vollständig · 🟡 APK/Device-Evidence offen  
> **iOS:** 🟢 echtes Xcode-App-Target vollständig · 🟡 Build/Signing/iPhone-Evidence offen  
> **Reale Release-Gates:** **1/7 PASS**  
> **V1.0 RC:** 🔴 **NO-GO**

## 🟢 Was Variante 2 jetzt konkret geändert hat

Die früheren Zustände `BUILD_STRUCTURE_ONLY` und `BUILD_CONCEPT_ONLY` sind nicht mehr der aktuelle Entwicklungsstand. Android und iOS besitzen jetzt eine echte Mobile-Laufzeitquelle mit der gemeinsamen Oberfläche, eigener persistenter Mobile-Datenschicht und nativen OS-Bridges.

### Android
`WebView → Mobile API → IndexedDB → NativeBridge → MediaRecorder / AlarmManager / NotificationManager / Share Intent / Dateiauswahl`

### iOS
`WKWebView → Mobile API → IndexedDB → NativeBridge → AVAudioRecorder / UNUserNotificationCenter / UIActivityViewController`

### Mobile-Datenschutz und Profile
- Profilwahl/-anlage beim Start,
- PIN exakt vier Ziffern,
- PBKDF2-SHA256 mit zufälligem Salt,
- kein Klartext-PIN,
- PIN wird pro App-Session erneut verlangt,
- PIN bleibt ausdrücklich **keine Datenverschlüsselung**,
- Daten/Assets/Einstellungen werden profilbezogen getrennt.

### Device-Acceptance bereits vorbereitet
Android und iOS enthalten einen eingebauten Acceptance-Modus. Auf echten Geräten prüft er Memo/Todo/Termin, echte Mikrofonaufnahme, Reminder-Pfad und Persistenz nach Prozess-Neustart. Nur dieser reale Nachweis darf Gate 06/07 auf `PASS` setzen.

## ⚠️ Noch kein Multi-Platform Release

Diese Linux-Laufzeit besitzt weder Android SDK/ADB noch macOS/Xcode. Deshalb wurden **kein APK und kein signiertes iOS-App** als bestanden ausgegeben. Die vollständige vierfache Binär-Asset-Backupredundanz auf Mobile ist umgesetzt und im Mobile-Core-Test mit vier Generationen, SHA-256-Prüfung und Restore nachgewiesen.

## 🚦 Aktueller Release-Gate-Stand

| Gate | Status |
|---|---|
| 8h Soak | 🟡 PRECHECK_PASS |
| Chromium | 🟡 BLOCKED |
| Firefox | 🟡 BLOCKED |
| Linux Mikrofon | 🟡 BLOCKED |
| echter Storage Failure | 🟢 PASS |
| Android APK + Device | 🟡 BLOCKED |
| iPhone X / iOS 16.7.16 | 🟡 BLOCKED |

**Release-Entscheidung: NO-GO.** Die neue Mobile-Source-Schicht beseitigt den Architekturblocker, ersetzt aber keine echten Builds und Geräte-Evidence.

---

# 📦 **V0.12.2 RELEASE-KONSOLIDIERUNG**
> **Status-/Versionsregistry:** 🟢 synchronisiert  
> **Mobile Source Acceptance:** 🟢 PASS  
> **Cross-Runtime-Parität:** 🟢 PASS  
> **4× Binär-Asset-Backup + Restore:** 🟢 PASS  
> **Android Runtime Source Paket:** 🟢 erstellt  
> **iOS Xcode Source Paket:** 🟢 erstellt  
> **Android nativer Build/Device:** 🟡 BLOCKED – Android SDK/ADB fehlt im aktuellen Runner  
> **iOS nativer Build/iPhone X:** 🟡 BLOCKED – macOS/Xcode fehlt im aktuellen Runner  
> **Reale Release-Gates:** **1/7 PASS**  
> **V1.0 RC:** 🔴 **NO-GO**


# 🔒 **OI - PROVOWARE - IO · V0.12.1**
## **RELEASE-GATE CLOSURE · FEATURE FREEZE**

> **Status:** 🔴 **NO-GO**  
> **Echte Release-Gates:** **1/7 PASS**  
> **V0.12 Kernbasis:** 🟢 **89/89 PASS**  
> **V0.12.1 Regression-Sanity:** 🟢 **29/29 PASS**  
> **Geschlossen:** echter Linux Storage-Failure  
> **Offen:** 8h-Soak · Chromium · Firefox · Linux-Mikrofon · Android · iPhone X/iOS 16.7.x  
> **Feature Freeze:** 🔒 AKTIV  
> **V1.0 RC:** **nicht freigegeben**

### Entscheidende Regel
Der Status kann nur durch `tools/release_gate/evaluate_release_gate.py` auf **GO** wechseln, wenn **7/7 Gates exakt `PASS`** melden.

---

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.12.0-RC-HARDENING**

> **V0.12 Hardening Core:** 🟢 PASS  
> **Automatisierte Regression:** 🟢 **89/89**  
> **100k Stress:** 🟢 PASS  
> **Asset-Kill/Recovery:** 🟢 PASS  
> **Full Restore DB+Assets:** 🟢 PASS  
> **Linux Portable E2E:** 🟢 PASS  
> **V1.0 RC / produktionsreif:** 🔴 **NO-GO** – externe Pflicht-Evidence fehlt noch  
> **Nächster Schritt:** offene Release-Gates schließen, keine neuen Features.

## 🚦 Warum noch kein V1.0?
Kern und Hardening sind grün. Offen bleiben 8h+-Soak, echte Chromium/Firefox-A11y-Evidence, Android/iOS-Gerätetests, physische Mikrofonaufnahme sowie native Disk-full/Read-only-Zielsystemtests.

## 📊 V0.12 Messwerte
| Bereich | Ergebnis |
|---|---:|
| Automatische Tests | **89/89 PASS** |
| 100k Insert | **2,202 s** |
| 100k DB-Größe | **~48,1 MiB** |
| Latest-100 Query | **21,12 ms** |
| große Assets | **40 / ~80 MiB** |
| Asset Backup | **40/40 verifiziert** |
| Service Startup | **0,622 s** |
| CI-Soak | **834 Ops / 10,01 s / integrity ok** |

---

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.11.0-NATIVE-MEDIA-PACKAGING**

> **Status:** 🟢 V0.11 FUNKTIONS-/PACKAGING-GATE GRÜN  
> **Audio-Staging/Commit:** 🟢  
> **Linux Aufnahme-Adapter:** 🟢 implementiert · Hardware-Mikrofon-Evidence 🟡 offen  
> **PDF Viewer:** 🟢 lokaler read-only Asset-Viewer  
> **TXT/MD Editor:** 🟢 revisionsgesichert  
> **Asset-Revisionshistorie:** 🟢  
> **Linux Portable:** 🟢 PASS  
> **Android:** 🟡 BUILD_STRUCTURE_ONLY  
> **iOS:** 🟡 BUILD_CONCEPT_ONLY  
> **Regression:** 🟢 43/43 PASS  
> **Nächster Schritt:** V0.12 Release-Candidate-Härtung / GO-NO-GO

**Produktfortschritt: ca. 96 %.**

---

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.10.0-CALENDAR-REMINDER-PLATFORM**

> **Status:** 🟢 V0.10 CORE-GATE GRÜN  
> **Kalender:** 🟢 Tag · Woche · Monat · Jahr  
> **Reminder Engine:** 🟢 Fälligkeit + Dedup  
> **Linux Capability Evidence:** 🟢 NATIVE_RUNTIME_PROBE  
> **Android:** 🟡 CONTRACT_ONLY – kein reales Gerät geprüft  
> **iOS:** 🟡 CONTRACT_ONLY – kein reales Gerät geprüft  
> **Chromium Visual/A11y:** 🟡 BLOCKED  
> **Firefox Visual/A11y:** 🟡 BLOCKED  
> **Regression:** 🟢 35/35 PASS  
> **Nächster Schritt:** V0.11 native Sprachaufnahme + PDF/Dokument-Viewer/-Editor + Packaging

**Produktfortschritt: ca. 91 %.**

---

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.9.0-ASSET-SAFETY**

> **Status:** 🟢 ASSET-SAFETY-GATE GRÜN  
> **Audio/Dokument Asset Intake:** 🟢  
> **Temp→fsync→Hash→Commit:** 🟢  
> **SHA-256 Asset-Manifeste:** 🟢  
> **Quota:** 🟢  
> **Quarantäne:** 🟢  
> **Asset Backup Verify:** 🟢  
> **Persistente Playlist:** 🟢  
> **Native Mikrofon-/PDF-Editor:** 🟡 bewusst noch Adapter-Gate  
> **Nächster Schritt:** V0.10 Kalender Tag/Woche/Jahr + Reminder Acceptance + Accessibility/Platform Gates

**Produktfortschritt: ca. 86 %.**

---
# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.8.0-INTERACTION-CALENDAR-ACCEPTANCE**

> **Status:** 🟢 V0.8 CORE-/INTERACTION-GATE GRÜN  
> **Regression:** 🟢 **58/58 PASS**  
> **Memo/Todo/Termin bearbeiten:** 🟢  
> **Monatskalender:** 🟢  
> **5er-Legende + Tagesfärbung:** 🟢  
> **Papierkorb-Wiederherstellung:** 🟢  
> **Diagnose-Privacy-Vorschau:** 🟢  
> **Chromium Visual Gate:** 🟡 BLOCKED durch `ERR_BLOCKED_BY_ADMINISTRATOR` in dieser Laufzeit  
> **Firefox Visual Gate:** 🟡 BLOCKED, Firefox-Engine hier nicht installiert  
> **Nächster Schritt:** V0.9 Sprachmemo + Dokument/PDF + Audioplayer + Asset-Safety

## 📊 Aktueller Stand

| Bereich | Zustand |
|---|---|
| Memo CRUD + Edit + Trash/Restore | 🟢 |
| Todo CRUD + Edit + Complete + Trash/Restore | 🟢 |
| Kalender Event Edit | 🟢 |
| echter Monatskalender | 🟢 |
| Tagesfarbe per Klick | 🟢 |
| fünf editierbare Kalenderfarben | 🟢 |
| persistentes Undo/Redo | 🟢 |
| Diagnose-TXT mit Privacy-Vorschau | 🟢 |
| direkte SQLite-Zugriffe aus UI | **0** |
| automatisierte Core-/Service-Regression | **58/58 PASS** |

**Produktfortschritt: ca. 80 %.**

---

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.7.0 · SERVICE-UI-BINDING**

> **Status:** 🟢 Memo/Todo/Kalender + Quick-Note an lokale Services angebunden  
> **Start unter Linux:** `STARTEN_LINUX.sh`  
> **Wichtig:** HTML nicht mehr direkt per `file://` öffnen; dadurch fehlte im Screenshot die Service-/CSS-Laufumgebung.  
> **Sicherheitsweg:** UI → localhost API → Domain → Mutation Queue → SQLite  

## 🚀 Schnellstart
1. ZIP entpacken.
2. `STARTEN_LINUX.sh` doppelklicken bzw. ausführen.
3. Browser öffnet `http://127.0.0.1:8765/index.html`.
4. Alle Daten bleiben im lokalen Projektordner `runtime/projektordner/`.

## 🟢 V0.7 neu
- Memo-UI mit sicherem Papierkorb
- Todo-UI mit Termin/Reminder und Abhaken
- Kalender-UI mit 5 Farben
- nächste 10 echte Aufgaben/Termine im Header
- Header-Schnelleingabe → feste TXT-Datei
- Datei öffnen über Standardprogramm
- Teilen über Mailclient, niemals Auto-Versand
- Undo/Redo
- lokale API-E2E-Tests

---
# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.6.0-PRESENTATION-SHELL · RESPONSIVE PRESENTATION SHELL**

> **Status:** 🟢 V0.6 SHELL GATE GRÜN  
> **Presentation-Code:** erstmals vorhanden  
> **Fachlogik in UI:** **0** – verbindlich getrennt  
> **Layouts:** Desktop · Kompakt · Mobil · Extra-klein  
> **Themes:** 4  
> **Schrift:** 80–200 %  
> **Bereichszoom:** 80–150 %  
> **Nächster Schritt:** V0.7 Service-Anbindung Memo/Todo/Kalender

## 🧭 UI-Umfang
**Header-Dashboard → Menü → Schnellstartleiste → leerer Arbeitsbereich → Kontextleiste → Footer/Debug → Mobile Drawer.**

Das visuelle Konzept orientiert sich am vorgegebenen dunklen Neon-Dashboard, bleibt aber ein eigenständiges, responsives System.

## 🛡️ Schutzregel
Schnelleingabe und Fachbuttons schreiben in V0.6 absichtlich **keine Daten**. Erst V0.7 darf sie über die vorhandenen Application/Domain-Services verbinden.

---

## 📚 Frühere Spezifikation
# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.5.0-STARTUP-PROFILE-CAPABILITY · PROFILE / SETTINGS / GUIDED FIRST START**

> **Status:** 🟢 V0.5 STARTUP/CAPABILITY GATE GRÜN  
> **UI-Code:** weiterhin bewusst **0 %**  
> **Daten-Schema:** V2 + geprüfte Migration V1→V2  
> **PIN:** 4-stellig, gesalzen gehasht, ausdrücklich keine Verschlüsselung  
> **Start:** System → Capability → Rechte → Projektordner → Profil/Settings → Checkpoint  
> **Nächster Schritt:** V0.6 responsive Presentation Shell nach Referenzmuster

## 📊 **Stand**
| Bereich | Zustand |
|---|---|
| Profile | 🟢 |
| 4-stelliger PIN | 🟢 |
| PIN-Zugriffsprotokoll | 🟢 |
| 4 persistente Themes | 🟢 Datenvertrag |
| Schrift 80–200 % | 🟢 Datenvertrag |
| Hilfemodus 1/2/3 | 🟢 |
| Projektordner-Preflight | 🟢 |
| Guided First Start | 🟢 |
| Linux Capability Adapter | 🟢 Referenz |
| Android Capability Contract | 🟢 Vertrag / native Evidence später |
| iOS Capability Contract | 🟢 Vertrag / native Evidence später |
| ausgelagerte deutsche Texte | 🟢 |
| finale UI | ⚪ 0 % |

**Produktfortschritt: ca. 57 %.**

---

## 📚 Frühere Versionen und fortgeltende Grundlagen

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.4.0-DOMAINMODULE · MEMO + TODO + KALENDER DOMAIN**

> **Status:** 🟢 DOMAIN GATE GRÜN  
> **UI-Code:** weiterhin bewusst 0 %  
> **Neu:** Memo · Todo · Kalender als echte Domainmodule  
> **Nächster Schritt:** V0.5 Profile + PIN + Einstellungen + Guided First Start + Capability/Berechtigungen

**Produktfortschritt: ca. 46 %.**

---

## Frühere Spezifikation

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.3.0-RECOVERY-ACCEPTANCE · TRANSACTION-KILL & RECOVERY ACCEPTANCE**

> **Status:** 🟢 V0.3 RECOVERY GATE GRÜN  
> **UI-Code:** weiterhin **0 %**  
> **Mutation Queue:** implementiert/geprüft  
> **Projekt-Locking:** implementiert/geprüft  
> **Fresh Restore:** implementiert/geprüft  
> **Kill Acceptance:** echte Subprozess-Kills vor/während/nach Commit  
> **Nächster Schritt:** V0.4 Memo + Todo + Kalender Domainmodule

## 📊 Aktueller Stand
| Bereich | Status |
|---|---|
| Persistenzkern | 🟢 |
| Mutation Queue | 🟢 |
| Projekt-Lock | 🟢 |
| Fresh Restore | 🟢 |
| Kill vor BEGIN | 🟢 |
| Kill nach BEGIN | 🟢 |
| Kill nach Write/vor Commit | 🟢 |
| Kill nach Commit | 🟢 |
| DB locked | 🟢 |
| beschädigte Entity | 🟢 erkannt |
| beschädigtes Backup | 🟢 abgelehnt |
| Undo/Redo-Semantik | 🟢 |
| OS-native Disk-full/Permission-Injection | 🟡 Plattform-Gate |

**Produktfortschritt: ca. 36 %.**

---

## 📚 Frühere Spezifikation und Grundlagen

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.2.0-DATENKERN · DATENKERN & PERSISTENCE CONTRACT**

> **Status:** 🟢 V0.2 DATENKERN-REFERENZ + CONTRACTS GEPRÜFT  
> **UI-Code:** weiterhin bewusst **nicht begonnen**  
> **Kanonische Persistenz:** SQLite + Datei-Assets  
> **Datenmutation:** Revision + Konfliktschutz + Journal + Checksums  
> **Backup:** konsistenter SQLite-Snapshot + SHA-256 + Restore-Öffnung/Integrity-Check  
> **Nächster Gate:** V0.3 Transaction-Kill & Recovery Acceptance

## 📊 **Stand**
| Bereich | Zustand |
|---|---|
| Architektur V0.1 | 🟢 FREIGEGEBEN |
| SQLite Schema V1 | 🟢 IMPLEMENTIERT |
| Referenz-Datenkern | 🟢 IMPLEMENTIERT |
| Revision-/Konfliktschutz | 🟢 GEPRÜFT |
| Soft Delete/Papierkorb-Grundlage | 🟢 GEPRÜFT |
| Atomare Dateioperation | 🟢 GEPRÜFT |
| Backup-Snapshot | 🟢 GEPRÜFT |
| Backup Integrity-Verifikation | 🟢 GEPRÜFT |
| echter Crash-/Kill-Nachweis | 🟡 V0.3 |
| finale Produkt-UI | ⚪ 0 % |

**Produktfortschritt gesamt: ca. 27 %.**

---

## 📚 V0.1-Grundlagen / fortgeltende Spezifikation

# 🟦🟪🟨 **OI - PROVOWARE - IO**
## **Multi-Memo-Modul-Tool 2026 / OI - Naqya - IO**
### **V0.1.0-ARCHITEKTUR · ARCHITEKTUR-/SPEZIFIKATIONSSTAND**

> **Status:** 🟡 ARCHITEKTUR DEFINIERT · UI-CODE NOCH NICHT BEGONNEN  
> **Zielplattformen:** Android · Linux · iPhone/iOS  
> **Prinzip:** Offline-first · modular · laiengeführt · datensicher · reparierbar · barrierearm  
> **Designfarben:** Neon-Türkis · leuchtendes Lila · Knallgelb + davon unabhängige Kontrastfarben  
> **Referenzbild:** Dashboard-Orientierungsmuster aus der Projektvorgabe; kein 1:1-Klon.

---

## 🧭 **Projektstatus auf einen Blick**

| Bereich | Zustand | Fortschritt |
|---|---:|---:|
| Anforderungen | 🟢 weitgehend definiert | 97 % |
| Architektur | 🟢 V0.1 spezifiziert | 100 % |
| Sicherheits-/Datenverträge | 🟢 V0.1 spezifiziert | 100 % |
| Datenmodell | 🟢 V0.1 spezifiziert | 100 % |
| Plattformadapter | 🟢 Schnittstellen geplant | 100 % |
| Gate-State-Machine | 🟢 spezifiziert | 100 % |
| UI-Implementierung | ⚪ bewusst noch nicht begonnen | 0 % |
| Runtime/Backend | ⚪ noch nicht begonnen | 0 % |
| Automatische Tests | 🟡 Architektur definiert | 20 % |
| Release-Pipeline | 🟡 Konzept definiert | 15 % |

**Gesamtfortschritt Produktentwicklung:** **≈ 18 %**  
**Gesamtfortschritt Planungs-/Spezifikationsphase V0.1:** **100 %**

---

## 🎯 **Produktziel**

Ein plattformübergreifendes, extrem einfach bedienbares Organisations- und Memo-Werkzeug für:

- Textmemos und Textdokumente
- Sprachmemos
- Todos mit Termin, Erinnerung, Abhaken und Archiv
- Kalender mit Tages-, Wochen-, Monats- und Jahresansicht
- fünf frei benennbare Kalenderfarben mit persistenter Legende
- Dokument-/PDF-Anzeige und später kontrollierter Bearbeitung
- Audio-Player mit persistenter Playlist
- frei speicherbare Zitate mit zufälliger Dashboard-Anzeige
- Debugging, Diagnose, Recovery und Self-Repair
- Profile mit 4-stelligem PIN als **Zugangsbarriere, nicht Verschlüsselung**
- sichere lokale Projektordner
- Undo/Redo, Papierkorb, Checkpoints und Generationen-Backups
- geführte Startprüfung mit transparenter Vor-/Nachvalidierung

---

## 🛡️ **Unverhandelbare Sicherheitsregeln**

1. **Keine destruktive Aktion ohne Vorprüfung und nachvollziehbare Vorschau.**
2. **Schreibvorgänge sind transaktional:** Temp → Prüfen → fsync/flush → atomarer Commit → Nachprüfung.
3. **Mindestens vier Wiederherstellungsstände:** zwei ältere, aktueller Zustand, zwei nachgelagerte Generationen soweit technisch möglich.
4. **Löschen bedeutet standardmäßig Papierkorb/Archiv – nicht endgültiges Vernichten.**
5. **Externe Ordner benötigen eine ausdrückliche Button-Bestätigung.**
6. **Keine automatische Ausführung importierter Dateien.**
7. **Diagnosedaten werden vor Versand gefiltert und angezeigt.**
8. **E-Mail-Teilen erfolgt nur nach expliziter Nutzerfreigabe.**
9. **Mehrfachinstanzen und parallele Schreibzugriffe werden gesperrt oder serialisiert.**
10. **Jede kritische Mutation besitzt PRE-, ACTION-, POST-, ROLLBACK- und EVIDENCE-Regeln.**

---

## 🏗️ **Architekturprinzip**

```text
UI / Dashboard / Bedienlogik
        │
Application Services / Use Cases
        │
Mutation Queue + Validation Contracts
        │
Domain-Kern / Datenmodelle
        │
Repositories / Persistence
        │
Platform Adapter
 ┌────────────┬────────────┬────────────┐
 Android      Linux        iOS
```

Die Plattformen teilen **Datenmodell, Kernlogik, Verträge, Testlogik und Designregeln**.  
Dateizugriff, Berechtigungen, Teilen, Benachrichtigungen, Hintergrundbetrieb und Standardeditor werden über getrennte Adapter gelöst.

---

## 🧩 **Geplante Kernmodule**

**Memo · Sprache · Todo · Kalender · Dokumente · PDF · Audio · Suche · Profil · Einstellungen · Hilfe · Backup/Recovery · Diagnose · Export/Import · Statistiken · Belohnungssystem · Entwicklerbereich · Self-Repair**

---

## 📁 **Dokumente in diesem Paket**

- `README.md` – Einstieg, Status und Regeln
- `TODO.md` – priorisierte, abhakbare Roadmap
- `AGENTS.md` – Agenten-/Entwicklungsregeln
- `BRAIN.md` – belastbare technische Erfahrungen und Fehlerwissen
- `GPT_TAGE_UND_WISSENSBUCH.md` – internes Arbeits-/Wissensbuch für GPT, max. 2000 Zeilen
- `CHANGELOG.md` – nachvollziehbare Änderungen
- `UPGRADE_POTENZIAL.md` – Verbesserungs-/Erweiterungspool
- `docs/ARCHITEKTUR__STATUS-FREIGEGEBEN__V0.1.md`
- `docs/SICHERHEIT_UND_DATENVERTRAEGE__STATUS-FREIGEGEBEN__V0.1.md`
- `docs/DATENMODELL__STATUS-FREIGEGEBEN__V0.1.md`
- `docs/GATE_STATE_MACHINE__STATUS-FREIGEGEBEN__V0.1.md`
- `docs/ENTWICKLUNGSDOKUMENTATION__STATUS-AKTIV__V0.1.md`
- `docs/PLATTFORM_ADAPTER__STATUS-ENTWURF__V0.1.md`
- `manifeste/*`
- `registry/PROJECT_STATUS.json`
- `registry/VERSION.json`
- `registry/FILE_STATUS_REGISTRY.json`

---

## 🚦 **Nächster freigegebener Schritt**

**V0.2 – Datenkern & Persistence Contract – ohne finale UI.**

Reihenfolge:

**Schema → Repositories → atomare Dateioperationen → Backup/Restore → Mutation Queue → Crash-/Kill-Tests → Evidence → erst danach UI-Anbindung.**

---

## ⚡ **Sofort-Hinweise**

- iOS kann keine beliebige Desktop-Self-Repair-Logik ausführen; deshalb Adapterprinzip.
- PIN ≠ Verschlüsselung.
- Hintergrund-Erinnerungen müssen pro Plattform separat akzeptanzgetestet werden.
- Ein Backup gilt erst als funktionsfähig, wenn ein automatischer Restore-Test bestanden wurde.
- README, TODO, CHANGELOG, BRAIN und PROJECT_STATUS werden bei jeder relevanten Iteration synchron aktualisiert.
