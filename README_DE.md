# TaskMaster Pro - CS50x Abschlussprojekt

#### Video Demo: [Fügen Sie hier Ihre YouTube-URL ein]

#### Beschreibung:

TaskMaster Pro ist eine moderne, mehrsprachige webbasierte Aufgabenverwaltungsanwendung, die als Abschlussprojekt für den CS50x-Kurs von Harvard entwickelt wurde. Es bietet ein umfassendes Aufgabenverwaltungssystem mit Benutzerauthentifizierung, Prioritätsstufen, Fälligkeitsdaten und Unterstützung für die englische und deutsche Sprache.

## 🌟 Hauptmerkmale

### Kernfunktionalität

- **Benutzerauthentifizierungssystem**
  - Sichere Registrierung mit Passwort-Hashing (Werkzeug)
  - Anmelde-/Abmeldefunktion mit Sitzungsverwaltung
  - Jeder Benutzer hat seine eigene private Aufgabenliste
  - Mindestsicherheitsanforderungen: 3+ Zeichen Benutzername, 6+ Zeichen Passwort
- **Erweiterte Aufgabenverwaltung**
  - ➕ Aufgaben mit Titel, Beschreibung, Priorität und Fälligkeitsdatum erstellen
  - ✏️ Bestehende Aufgaben mit einer schönen modalen Oberfläche bearbeiten
  - ✅ Aufgaben als erledigt/unerledigt markieren mit visuellem Feedback
  - 🗑️ Aufgaben mit Bestätigungsdialog löschen
  - 📊 Echtzeit-Statistik-Dashboard (Gesamt-, erledigte, ausstehende Aufgaben)
  - 🎯 Prioritätssystem: Hoch (Rot), Mittel (Gelb), Niedrig (Grün)
  - 📅 Fälligkeitsdatum-Verfolgung mit Kalender-Datumsauswahl
- **Mehrsprachige Unterstützung** 🌍
  - **Englisch (EN)** 🇬🇧 - Vollständige Benutzeroberflächenübersetzung
  - **Deutsch (DE)** 🇩🇪 - Vollständige deutsche Übersetzung
  - Einfacher Sprachwechsel mit visuellen Umschaltflächen
  - Sprachpräferenz in der Sitzung gespeichert
  - Alle benutzerseitigen Texte, einschließlich Flash-Nachrichten, sind übersetzt

### Benutzeroberfläche

- Modernes Farbverlauf-Design mit violettem/lila Thema
- Sauberes, intuitives Layout mit kartenbasiertem Design
- Interaktive Hover-Effekte und sanfte Übergänge
- Responsives Design für Mobilgeräte, Tablets und Desktops
- Modale Bearbeitung (kein Neuladen der Seite)
- Visuelles Feedback für alle Aktionen mit Emoji-Symbolen
- Automatisch ausblendende Flash-Nachrichten nach 5 Sekunden
- Tastenkombinationen (Strg/Cmd + K zum Fokussieren der Aufgabenhinzufügung)

## 🛠️ Technologiestapel

- **Backend**: Python 3 mit Flask-Framework
- **Datenbank**: SQLite3 mit relationalem Schema
- **Frontend**: HTML5, CSS3 (Grid, Flexbox, CSS-Variablen, Animationen)
- **JavaScript**: Vanilla JS für Interaktivität und Formularvalidierung
- **Sicherheit**: Werkzeug für Passwort-Hashing, Flask-Sitzungen
- **Internationalisierung**: Benutzerdefiniertes Übersetzungssystem mit wörterbuchbasiertem Ansatz

## 📁 Projektstruktur

```
todo_app/
│
├── app.py                  # Haupt-Flask-Anwendung mit Übersetzungen
├── project.db              # SQLite-Datenbank (wird beim ersten Start automatisch erstellt)
├── README.md               # Diese Dokumentationsdatei
├── README_DE.md            # Deutsche Dokumentation (Zusammenfassung)
│
├── templates/
│   ├── layout.html         # Basis-Template mit Navigation & Sprachumschalter
│   ├── index.html          # Haupt-Dashboard mit Aufgabenliste
│   ├── login.html          # Anmeldeseite (mehrsprachig)
│   └── register.html       # Registrierungsseite (mehrsprachig)
│
└── static/
    ├── style.css           # Modernes CSS-Styling mit Animationen
    └── script.js           # Interaktive JavaScript-Funktionen
```

## 🚀 Installation & Einrichtung

### Voraussetzungen

- Python 3.7 oder höher
- pip (Python-Paketmanager)
- Moderner Webbrowser (Chrome, Firefox, Safari, Edge)

### Schritt-für-Schritt-Installation

1. **Flask installieren**
   
   ```bash
   pip install flask
   ```
1. **Zum Projektverzeichnis navigieren**
   
   ```bash
   cd todo_app
   ```
1. **Anwendung ausführen**
   
   ```bash
   python app.py
   ```
1. **Browser öffnen**
   
   ```
   http://127.0.0.1:5000/
   ```
1. **Ersteinrichtung**
- Die Datenbank (`project.db`) wird automatisch erstellt
- Registrieren Sie ein neues Konto, um zu beginnen
- Wählen Sie Ihre bevorzugte Sprache (EN/DE) über den Sprachumschalter

## 💡 Benutzerhandbuch

### Erste Schritte

1. **Registrieren**: Erstellen Sie ein neues Konto
- Benutzername: mindestens 3 Zeichen
- Passwort: mindestens 6 Zeichen
- Bestätigen Sie Ihr Passwort
1. **Sprache wählen**: Klicken Sie auf 🇬🇧 EN oder 🇩🇪 DE in der Navigationsleiste
1. **Anmelden**: Verwenden Sie Ihre Anmeldedaten, um auf Ihr Dashboard zuzugreifen
1. **Aufgaben hinzufügen**: Füllen Sie das Aufgabenformular aus mit:
- Titel (erforderlich)
- Beschreibung (optional)
- Priorität: Niedrig/Mittel/Hoch
- Fälligkeitsdatum (optional)
1. **Aufgaben verwalten**:
- ✅ Klicken Sie, um als erledigt/unerledigt zu markieren
- ✏️ Aufgabendetails im modalen Fenster bearbeiten
- 🗑️ Mit Bestätigung löschen

### Tastenkombinationen

- `Strg/Cmd + K`: Schneller Fokus auf das Eingabefeld „Aufgabe hinzufügen“
- `Escape`: Bearbeitungs-Modalfenster schließen

### Sprachwechsel

- Klicken Sie auf 🇬🇧 EN für die englische Benutzeroberfläche
- Klicken Sie auf 🇩🇪 DE für die deutsche Benutzeroberfläche
- Die Sprachpräferenz wird während Ihrer Sitzung gespeichert
- Funktioniert auf allen Seiten (Anmeldung, Registrierung, Dashboard)

## 🗄️ Datenbankschema

### Benutzertabelle (Users Table)

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Aufgabentabelle (Tasks Table)

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    done BOOLEAN NOT NULL DEFAULT 0,
    priority TEXT DEFAULT 'medium',
    due_date TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
```

## 🎯 Designentscheidungen

### Warum Flask?

Flask wurde aufgrund seiner Einfachheit und Flexibilität gewählt, was es perfekt für ein CS50-Abschlussprojekt macht. Es bietet gerade genug Struktur, ohne überwältigend komplex zu sein, und verfügt über eine ausgezeichnete Dokumentation für Anfänger.

### Warum SQLite?

- **Leichtgewichtig**: Kein separater Datenbankserver erforderlich
- **Portabel**: Datenbank in einer einzigen Datei
- **Integriert**: Teil der Standardbibliothek von Python
- **Perfekt zum Lernen**: Leicht zu verstehen und zu debuggen
- **Geeignet für Einzelbenutzeranwendungen**: Ideal für diesen Anwendungsfall

### Warum ein benutzerdefiniertes Übersetzungssystem?

Anstatt komplexe Bibliotheken wie Flask-Babel zu verwenden:

- **Einfachheit**: Leicht zu verstehen und zu warten
- **Lehrreich**: Zeigt eine klare Implementierung von i18n-Konzepten
- **Leichtgewichtig**: Keine zusätzlichen Abhängigkeiten
- **Flexibel**: Einfache Erweiterung um weitere Sprachen in der Zukunft
- **CS50-geeignet**: Demonstriert Programmierkonzepte klar

### Warum sitzungsbasierte Authentifizierung?

- **Sicher**: Passwörter werden gehasht, nicht im Klartext gespeichert
- **Unkompliziert**: Einfach zu implementieren und zu verstehen
- **Keine externen Abhängigkeiten**: Verwendet die integrierte Sitzungsverwaltung von Flask
- **Geeignet zum Lernen**: Perfekt für Demonstrationszwecke

### UI/UX-Designentscheidungen

- **Farbverlauf-Hintergründe**: Erzeugt ein modernes, hochwertiges Gefühl
- **Farbcodierte Prioritäten**: Visuelle Unterscheidung hilft beim schnellen Scannen
- **Modale Bearbeitung**: Reibungsloseres Erlebnis ohne Neuladen der Seite
- **Responsives Layout**: CSS Grid und Flexbox gewährleisten Kompatibilität
- **Emoji-Symbole**: Fügen Persönlichkeit hinzu und verbessern die visuelle Erkennung
- **Automatisch ausblendende Nachrichten**: Saubere Benutzeroberfläche ohne manuelle Bestätigung
- **Sanfte Animationen**: Professionelles Gefühl mit CSS-Übergängen

## 🔒 Sicherheitsmerkmale

✅ **Passwortsicherheit**

- Passwörter werden mit Werkzeugs `generate_password_hash()` gehasht
- Keine Speicherung von Passwörtern im Klartext
- Sichere Passwortüberprüfung mit `check_password_hash()`

✅ **Verhinderung von SQL-Injection**

- Alle Abfragen verwenden parametrisierte Anweisungen
- Keine String-Verkettung für SQL-Abfragen

✅ **Sitzungssicherheit**

- Geheimer Schlüssel für die Sitzungsverschlüsselung
- Benutzer-ID wird in der Sitzung gespeichert, nicht in URL-Parametern
- Automatische Sitzungsbereinigung beim Abmelden

✅ **Eingabevalidierung**

- Clientseitige Validierung mit HTML5-Attributen
- Serverseitige Validierung für alle Eingaben
- Mindestlängenanforderungen werden durchgesetzt

✅ **CSRF-Schutz**

- Flask-sitzungsbasierter Schutz
- Formulare verwenden die POST-Methode für Zustandsänderungen

## 🎓 CS50-Anforderungserfüllung

✅ **Projektkomplexität**

- Python-Projekt mit mehreren Dateien
- Datenbankintegration mit relationalem Schema
- Benutzerauthentifizierungssystem
- Volle CRUD-Operationen (Erstellen, Lesen, Aktualisieren, Löschen)
- Mehrsprachige Unterstützung

✅ **Kreativität & Einzigartigkeit**

- Modernes UI-Design mit Farbverlauf-Themen
- Mehrsprachige Benutzeroberfläche (EN/DE)
- Prioritätssystem mit Farbcodierung
- Statistik-Dashboard
- Modale Bearbeitung
- Verfolgung des Fälligkeitsdatums

✅ **Technische Implementierung**

- Sauberer, gut kommentierter Code
- Korrekte Trennung der Belange (MVC-Muster)
- Wiederverwendbares Template-System
- CSS-Variablen für wartbares Styling
- JavaScript für verbesserte Interaktivität

✅ **Dokumentation**

- Umfassende README.md
- Deutsche Zusammenfassung (README_DE.md)
- Klare Code-Kommentare
- Datenbankschema-Dokumentation

## 📹 Video-Demo-Anforderungen

Die Demo-Video beinhaltet:

1. **Einführung** (30 Sekunden)
- Name, Standort, GitHub- & edX-Benutzername
- Projektmotivation und Ziele
1. **Live-Demonstration** (2 Minuten)
- Registrierungsprozess
- Sprachwechsel (EN ↔ DE)
- Anmeldefunktion
- Hinzufügen von Aufgaben mit unterschiedlichen Prioritäten
- Festlegen von Fälligkeitsdaten
- Bearbeiten einer Aufgabe über das Modal
- Markieren von Aufgaben als erledigt
- Statistik-Dashboard
- Löschen einer Aufgabe
- Abmelden
1. **Code-Übersicht** (30 Sekunden)
- Kurzer Überblick über die wichtigsten Dateien
- Erklärung des Übersetzungssystems
- Datenbankschema
- Sicherheitsmerkmale

## 🌍 Unterstützte Sprachen

### Englisch (EN) 🇬🇧

- Vollständige Benutzeroberflächenübersetzung
- Alle Formulare und Schaltflächen
- Flash-Nachrichten und Benachrichtigungen
- Hilfetext und Platzhalter

### Deutsch (DE) 🇩🇪

- Vollständige deutsche Übersetzung
- Alle Formulare und Schaltflächen
- Flash-Nachrichten und Benachrichtigungen
- Hilfetext und Platzhalter

**Möchten Sie weitere Sprachen hinzufügen?** Fügen Sie einfach Übersetzungen zum `TRANSLATIONS`-Wörterbuch in `app.py` hinzu.

## 🚀 Ideen für zukünftige Verbesserungen

Potenzielle Funktionen für zukünftige Versionen:

- [ ] Aufgabenkategorien/-tags mit Filterung
- [ ] Suchfunktion über Aufgaben hinweg
- [ ] Aufgabenfreigabe zwischen Benutzern
- [ ] E-Mail-Benachrichtigungen für Fälligkeitsdaten
- [ ] Umschalter für den Dunkelmodus
- [ ] Erweiterte Sortieroptionen (nach Datum, Priorität, Titel)
- [ ] Export von Aufgaben nach CSV/PDF
- [ ] Mobile App-Version (iOS/Android)
- [ ] Wiederkehrende Aufgaben
- [ ] Unteraufgaben und Checklisten
- [ ] Dateianhänge für Aufgaben
- [ ] Aufgabenkommentare/-notizen
- [ ] Anpassung des Benutzerprofils
- [ ] Zusätzliche Sprachen (Spanisch, Französisch, Chinesisch)

## 📝 Anweisungen zur Einreichung

```bash
cd todo_app
submit50 cs50/problems/2025/x/project
```

Überprüfen Sie den Einreichungsstatus unter: https://cs50.me/

## 🐛 Bekannte Einschränkungen

- Die Sprachpräferenz wird nach dem Abmelden nicht beibehalten (nur sitzungsbasiert)
- Einzelbenutzerdatenbank (SQLite) - nicht für den Produktionsbetrieb mit hohem Datenverkehr geeignet
- Keine Funktion zum Zurücksetzen des Passworts
- Keine E-Mail-Verifizierung
- Nur grundlegende Validierung (keine komplexen Passwortanforderungen)

Diese Einschränkungen sind für den Umfang eines CS50-Abschlussprojekts und zu Lernzwecken beabsichtigt.

## 👨‍💻 Autor

Dieses Projekt wurde als Abschlussprojekt für **CS50x: Einführung in die Informatik** der Harvard University erstellt.

- **Kurs**: CS50x 2025
- **Projekttyp**: Abschlussprojekt
- **Technologien**: Python, Flask, SQLite, HTML, CSS, JavaScript
- **Besondere Merkmale**: Mehrsprachige Unterstützung (EN/DE)

## 📄 Lizenz

Dieses Projekt wurde zu Bildungszwecken im Rahmen von CS50x erstellt. Sie können es gerne als Inspiration für Ihre eigenen Projekte verwenden, aber bitte beachten Sie die Richtlinien zur akademischen Ehrlichkeit von CS50, wenn Sie ein aktueller Student sind.

## 🙏 Danksagungen

- **Harvard University** und das **CS50-Team** für einen unglaublichen Kurs
- **David J. Malan** für inspirierenden Unterricht und Kursgestaltung
- **Flask-Community** für ausgezeichnete Dokumentation und Ressourcen
- **CS50 Discord-Community** für Unterstützung und Motivation
- Alle CS50-Studenten weltweit, die sich gegenseitig inspirieren

-----

## 📊 Projektstatistiken

- **Gesamtzahl der Codezeilen**: ~1.500+ Zeilen
- **Python**: ~400 Zeilen (app.py)
- **HTML**: ~500 Zeilen (4 Templates)
- **CSS**: ~450 Zeilen (style.css)
- **JavaScript**: ~150 Zeilen (script.js)
- **Unterstützte Sprachen**: 2 (Englisch, Deutsch)
- **Übersetzungsschlüssel**: 50+ eindeutige Zeichenketten
- **Datenbanktabellen**: 2 (users, tasks)
- **Routen/Endpunkte**: 9 Flask-Routen
- **Funktionen**: 15+ Hauptfunktionen

-----

## 💬 Kontakt & Support

Wenn Sie dieses Projekt zum Lernen oder zur Inspiration verwenden:

- Sie können es gerne forken und ändern
- Melden Sie Fehler oder Vorschläge über GitHub Issues
- Teilen Sie Ihre Verbesserungen mit der Community

-----

**„This was CS50!“** 🎓

Erstellt mit ❤️ für das CS50x Abschlussprojekt 2025
