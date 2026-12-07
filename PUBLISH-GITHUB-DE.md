# GitHub Pages veröffentlichen – Kurzanleitung

Das Repository ist so vorbereitet, dass GitHub Pages die Website automatisch ausliefert.

## 1. Repository erstellen

1. Bei GitHub anmelden.
2. **New repository** auswählen.
3. Repository-Name: `cosmic-lung-hypothesis`
4. Sichtbarkeit: **Public** (eine öffentliche GitHub-Pages-Seite ist gewünscht).
5. Das Repository zunächst leer erstellen; keine README oder .gitignore automatisch anlegen.

## 2. Dateien hochladen

1. Das ZIP-Paket entpacken.
2. Den gesamten Inhalt des Ordners `cosmic-lung-github-page` in das Stammverzeichnis des neuen GitHub-Repositories hochladen.
3. Besonders wichtig: `.github/workflows/pages.yml` muss mit hochgeladen werden. Falls GitHub versteckte Dateien im Dateiauswahldialog nicht zeigt, nutze GitHub Desktop oder Git über die Kommandozeile.
4. Alle Änderungen auf den Branch `main` committen.

## 3. GitHub Pages aktivieren

1. Im Repository **Settings → Pages** öffnen.
2. Unter **Build and deployment** bei **Source** `GitHub Actions` auswählen.
3. Danach im Reiter **Actions** den Lauf `Deploy Cosmic Lung site to GitHub Pages` verfolgen.
4. Nach erfolgreicher Bereitstellung zeigt GitHub unter **Settings → Pages** die öffentliche Website-Adresse an.

Bei dem Repository-Namen `cosmic-lung-hypothesis` lautet die übliche Adresse:

`https://DEIN-GITHUB-NAME.github.io/cosmic-lung-hypothesis/`

`DEIN-GITHUB-NAME` muss durch den tatsächlichen GitHub-Benutzernamen ersetzt werden.

## Alternative: Upload mit Git

Im entpackten Ordner ein Terminal öffnen und nach Erstellung des leeren GitHub-Repositories folgende Befehle mit dem eigenen GitHub-Namen ausführen:

```bash
git init
git add .
git commit -m "Publish Cosmic Lung Hypothesis website"
git branch -M main
git remote add origin https://github.com/DEIN-GITHUB-NAME/cosmic-lung-hypothesis.git
git push -u origin main
```

Anschließend GitHub Pages wie oben auf `GitHub Actions` stellen.

## Vor der Veröffentlichung

Die Seite enthält den vollständigen Namen des Autors, die Manuskripte, Simulationen und Forschungsdaten. GitHub Pages ist öffentlich erreichbar. Bitte das Paket nur veröffentlichen, wenn diese Inhalte öffentlich zugänglich sein sollen.
