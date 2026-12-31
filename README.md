# Heikes Märchenhof

Ein gemütliches Hofspiel fürs Handy, mit viel Liebe gemacht. Kein echtes Geld, keine Werbung, keine Zeitnot, komplett auf Deutsch.

Heike erbt ein kleines, windschiefes Häuschen im Erdbeertal. Drumherum: Wildnis, ein kaputter Brunnen und ein sehr gesprächiger Vogel. Alles Weitere baut sie selbst auf: Beete, Bäume, Ställe, Werkstuben und ein ganzes Tal voller Freunde. Die Geschichte hat fünf Bücher mit zusammen 48 Kapiteln und 288 Aufgaben. Dazu kommen 112 Freundschaftsgeschichten, 80 kleine Augenblicke, 24 Märchen und viel Post.

**Neu in 1.1.1:** Scheune, Markt, Verkaufsstand, Mühle, Werkstuben und Brunnen haben jetzt auch einen Knopf „Verschieben“. Beim Antippen zählt nur noch, was man wirklich sieht. Post, Festtage, Geburtstag und Neujahrsgeschenk kommen jetzt ab dem zweiten Kapitel an.

**Neu in 1.1.0:**
- acht Helfer, die gegen Stundenlohn mitarbeiten, auch bei geschlossenem Spiel
- fünf neue Freunde, dazu Hund, Katze, Robben und Pinguine
- zwanzig neue Kapitel und sechs neue zugewachsene Gebiete, darunter die Muschelbucht am Meer und das Feental, mit einem zweiten Kartenblatt
- Angeln am Bach, am See und am Meer mit einem Fischbuch für 21 Arten
- Lesestube mit Märchenstunde, Briefkiste und Rosalies Tagebuch
- 24 besondere Tage im Jahr, ein Adventskalender, ein Neujahrsfest mit Feuerwerk und Glücksschweinchen und eine Feier zu Heikes Geburtstag (Datum in den Einstellungen, bleibt nur auf dem Handy)
- viele neue Pflanzen, Bäume, Tiere, Rezepte und Dekorationen

Alles steckt schon in der App und läuft ohne Internet. Man muss also monatelang nichts aktualisieren.

---

## In fünf Schritten zum fertigen Spiel

### 1. Unity installieren
1. Lade den **Unity Hub** von [unity.com/download](https://unity.com/download) und melde dich an. Die kostenlose „Personal“-Lizenz genügt.
2. Installiere im Hub unter **Installs** die Version **6000.3.31f1** (Unity 6.3 LTS).
3. Setze dabei Häkchen bei **Android Build Support** und den beiden Unterpunkten **OpenJDK** und **Android SDK & NDK Tools**.

### 2. Projekt öffnen
1. Entpacke die ZIP-Datei in einen Ordner mit kurzem Pfad, zum Beispiel `C:\Spiele\HeikesMaerchenhof`.
2. Unity Hub → **Projects** → **Add** → **Add project from disk** → diesen Ordner wählen.
3. Projekt anklicken. Das erste Öffnen dauert eine Weile, weil Unity alle Bilder einliest.

### 3. Spiel zusammenbauen lassen
Oben im Menü: **Tools → Heikes Maerchenhof → 1. Generate Complete Game**

Damit entstehen Schriften, Materialien, Bausteine, beide Szenen und alle Android-Einstellungen. Am Ende erscheint ein Bericht. Danach oben auf **Play** drücken und losspielen. Stelle das Spielfenster (Game) am besten auf 20:9 im Querformat.

Den Menüpunkt darfst du beliebig oft wiederholen. Er baut die Szenen und Bausteine neu, deine Bilder, Lieder und Spielstände bleiben erhalten.

### 4. Deine Musik einsetzen
1. Lege deine Lieder in den Ordner `Assets/_Project/Audio/Music/`:
   - `MainMenu_Theme` für das Hauptmenü
   - `Gameplay_Theme` für den Hof
   - alle weiteren Lieder laufen danach auf dem Hof mit
2. Erlaubt sind `.wav`, `.ogg` und `.mp3`.
3. Menü: **Tools → Heikes Maerchenhof → 2. Refresh Custom Art & Music Overrides**

Solange dort nichts liegt, spielt eine sanfte, im Spiel erzeugte Harfe.

### 5. Aufs Handy bringen
1. Menü: **Tools → Heikes Maerchenhof → 4. Build Android APK**, Speicherort wählen, warten.
2. Schicke die APK aufs Handy, per USB-Kabel, Cloud oder Messenger.
3. Tippe sie dort an. Android fragt einmal, ob du **Apps aus dieser Quelle** erlauben möchtest. Danach installieren.

Das Spiel braucht Android 7.1 oder neuer und einen 64-Bit-Prozessor.

> **Ganz wichtig für spätere Updates:** Android legt eine neue Version nur dann über die alte, wenn beide mit demselben Schlüssel signiert sind. Lege dir deshalb vor der ersten Installation einen eigenen Schlüssel an (siehe unten) und bewahre ihn gut auf. Ohne ihn müsste das Spiel vor dem Update gelöscht werden. Der Spielstand lässt sich dann nur über den Sicherungscode retten (Einstellungen → „Code kopieren“).

---

## Einen Signaturschlüssel anlegen

1. In Unity: **Edit → Project Settings → Player → Android → Publishing Settings → Keystore Manager**
2. **Keystore… → Create New → Anywhere**, zum Beispiel `heike.keystore`, *außerhalb* des Projektordners speichern.
3. Passwort wählen, darunter einen Alias (zum Beispiel `heike`) mit Passwort anlegen, **Add Key**.
4. Datei und Passwörter sicher aufbewahren. Beides gehört niemals ins Repository.

---

## Automatisch über GitHub

Damit kann das Spiel Updates selbst finden und Überraschungspost empfangen.

1. Lege auf GitHub ein **öffentliches** Repository an. Nur dann kann das Handy ohne Anmeldung nach Updates sehen. Alles darin kann jeder lesen, schreib also nichts Privates hinein.
2. Installiere [Git LFS](https://git-lfs.com) und führe einmal `git lfs install` aus. Lade dann das Projekt hoch.
3. Trage in `Assets/_Project/Resources/Data/github_config.json` deinen GitHub-Namen bei `repoOwner` und den Repository-Namen bei `repoName` ein.
4. Öffne im Repository **Settings → Secrets and variables → Actions** und lege diese Geheimnisse an:

| Name | Inhalt |
| --- | --- |
| `UNITY_LICENSE` | kompletter Inhalt deiner Unity-Lizenzdatei (`.ulf`), siehe [Anleitung von GameCI](https://game.ci/docs/github/activation) |
| `UNITY_EMAIL` | E-Mail deines Unity-Kontos |
| `UNITY_PASSWORD` | Passwort deines Unity-Kontos |
| `ANDROID_KEYSTORE_BASE64` | dein Schlüssel als Base64-Text |
| `ANDROID_KEYSTORE_PASS` | Passwort des Schlüssels |
| `ANDROID_KEYALIAS_NAME` | Name des Alias, zum Beispiel `heike` |
| `ANDROID_KEYALIAS_PASS` | Passwort des Alias |

Den Base64-Text bekommst du unter Windows in der PowerShell so:

```powershell
[Convert]::ToBase64String([IO.File]::ReadAllBytes("C:\Pfad\heike.keystore")) | Set-Clipboard
```

5. Neue Version veröffentlichen:

```bash
git tag v1.0.1
```

```bash
git push origin v1.0.1
```

GitHub baut dann `HeikesMaerchenhof-v1.0.1.apk` und legt sie mit einer Liste der Änderungen als Release bereit. Beim nächsten Start meldet das Spiel: „Ein neues Update für Heikes Märchenhof ist da!“

Verwende für die APK, die du selbst baust, und für GitHub immer denselben Schlüssel.

### Ein Link zum Installieren
Im Ordner `docs` liegt eine fertige Seite mit Bildern, großem Installationsknopf und einfacher Anleitung.

1. Im Repository: **Settings → Pages → Build and deployment**
2. **Source:** „Deploy from a branch“, **Branch:** `main`, Ordner `/docs`, dann **Save**
3. Nach etwa einer Minute steht oben der Link, zum Beispiel `https://DEINNAME.github.io/DEINREPOSITORY/`

Diesen Link kannst du verschicken. Der Knopf erscheint, sobald ein Release mit einer APK existiert, und zeigt immer auf die neueste Version.

### Überraschungspost verschicken
Bearbeite `content/remote_content.json` und erhöhe `version` um eins. Das Spiel holt sich die Datei beim nächsten Start mit Internet.

- **Briefe** (`letters`): `id` muss neu sein. `from` ist die Unterschrift, `since` und `until` sind der erste und letzte Tag (JJJJ-MM-TT). Als `giftItem` geht jede Ware, außerdem `taler` und `stars`.
- **Bonusaufgaben** (`quests`): `giver` ist zum Beispiel `berta`, `fridolin` oder `puenktchen`. Mögliche Ziele: `harvest`, `water`, `craft`, `collect`, `feed`, `pet`, `sell`, `order`, `clear`, `plant`.

---

## Eigene Bilder und Geräusche

| Ordner | Wofür |
| --- | --- |
| `Assets/_Project/Art/Overrides/` | deine Bilder, haben immer Vorrang |
| `Assets/_Project/Art/External_Free/` | freie Bilder aus dem Netz |
| `Assets/_Project/Audio/SFX_Free/` | freie Geräusche |

Die Datei muss genauso heißen wie das Original. Beispiel: `bld_haus_1.png` in `Overrides` ersetzt Heikes erstes Häuschen. Die Originale liegen unter `Assets/_Project/Art/World/`. Danach Menüpunkt 2 ausführen. Trage fremde Werke bitte in `CREDITS_AND_LICENSES.md` ein.

Namen der Geräusche: `auf`, `bauen`, `glitzer`, `level`, `piep`, `plopp`, `quest`, `saat`, `seite`, `taler`, `text`, `tier_alpaka`, `tier_biene`, `tier_einhorn`, `tier_ente`, `tier_eule`, `tier_huhn`, `tier_kuh`, `tier_pony`, `tier_schaf`, `tier_schwan`, `tier_schwein`, `tier_ziege`, `tipp`, `wasser`, `zu`.

---

## Wenn etwas hakt

- **Prüfbericht:** Tools → Heikes Maerchenhof → **3. Validate Project & Android Settings** sagt dir verständlich, was fehlt.
- **Rote Meldungen in der Konsole:** Text kopieren und nachfragen, das lässt sich fast immer schnell lösen.
- **Das Spiel ruckelt:** Einstellungen → „Akku schonen“ stellt auf ruhige 30 Bilder pro Sekunde.
- **Neues Handy:** Einstellungen → „Code kopieren“, auf dem neuen Handy einfügen und „Hof laden“ tippen.

## Aufbau des Projekts

```
Assets/_Project/
  Art/            Bilder, Schriften, App-Symbol
  Audio/          deine Musik und Geräusche
  Resources/Data/ Geschichte, Pflanzen, Tiere, Rezepte, Preise
  Scripts/        der gesamte Spielcode
  Shaders/        Wind, Feenschimmer, Wasser
content/          Überraschungspost
docs/             Installationsseite zum Verschicken
.github/          automatischer Bau der APK
```
