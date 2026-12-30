using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Einstellungen: Klang, Lesbarkeit, Handy, Jahreszeit und Sicherungscode.</summary>
    public class SettingsUI : UIWindow
    {
        public static SettingsUI Instance { get; private set; }
        protected override string Title { get { return "Einstellungen"; } }
        protected override Vector2 Size { get { return new Vector2(1500, 930); } }

        private RectTransform content;
        private ScrollRect scroll;
        private float y;
        private TMP_InputField code;

        protected override void Awake() { Instance = this; }
        protected override void Build() { content = UIFactory.Scroll(frame, 0, -34, 1360, 770, out scroll); }

        private RectTransform Row(string name, string info, float height = 104)
        {
            Image c = UIFactory.Panel(content, "ui_card", 0, 0, 1340, height, false);
            UIFactory.Top(c.rectTransform, 0, y);
            y += height + 10;
            RectTransform m = UIFactory.Rect("Mitte", c.transform, 0, 0, 10, 10);
            float t = height * 0.5f - 52;
            UIFactory.Text(m, name, -330, t + (info.Length > 0 ? 18 : 0), 600, 46, 32, TextAlignmentOptions.Left, true);
            if (info.Length > 0) UIFactory.Text(m, info, -330, t - 24, 600, 36, 22, TextAlignmentOptions.Left).color = UIFactory.InkSoft;
            return m;
        }

        private static void Changed()
        {
            GameManager.ApplyPerformance();
            EventBus.RaiseSettings();
            GameManager.SaveSoon();
        }

        public override void Refresh()
        {
            SettingsData s = GameManager.Save.settings;
            UIFactory.Clear(content);
            y = 6;
            UIFactory.Slider(Row("Musik", AudioManager.UsesOwnMusic(SceneManager.GetActiveScene().name == "MainMenu") ? "Musik: Mit Liebe selbst gemacht" : "Sanfte Harfenklänge"), 360, 0, 540, s.music, v => { s.music = v; GameManager.SaveSoon(); });
            UIFactory.Slider(Row("Naturgeräusche", "Vögel, Wind, Grillen und Regen"), 360, 0, 540, s.nature, v => { s.nature = v; GameManager.SaveSoon(); });
            UIFactory.Slider(Row("Soundeffekte", "Tiere, Ernte und Knöpfe"), 360, 0, 540, s.sfx, v => { s.sfx = v; GameManager.SaveSoon(); });
            RectTransform p = Row("Pause zwischen den Liedern", "Zeit, um nur der Natur zu lauschen");
            bool pause = s.musicPause > 0.01f;
            UIFactory.Button(p, pause ? "ui_btn_wood" : "ui_btn_green", "Ohne", 250, 0, 240, 74, () => { s.musicPause = 0f; Changed(); Refresh(); }, 29);
            UIFactory.Button(p, pause ? "ui_btn_green" : "ui_btn_wood", "6 Sekunden", 510, 0, 260, 74, () => { s.musicPause = 6f; Changed(); Refresh(); }, 29);
            UIFactory.Switch(Row("Große Schrift", "Alle Texte noch besser lesbar"), 540, 0, s.bigFont, v => { s.bigFont = v; Changed(); });
            UIFactory.Switch(Row("Immer sonnig", "Kein Abend, keine Nacht, kein Regen"), 540, 0, s.alwaysSunny, v => { s.alwaysSunny = v; Changed(); });
            UIFactory.Switch(Row("Vibration", "Sanftes Tippen beim Ernten und Bauen"), 540, 0, s.haptics, v => { s.haptics = v; Changed(); });
            UIFactory.Switch(Row("Akku schonen", "30 statt 60 Bilder pro Sekunde"), 540, 0, s.batterySaver, v => { s.batterySaver = v; Changed(); });

            RectTransform f = Row("Jahreszeit", "Welches Fest feiert dein Tal gerade?", 190);
            string[] ids = { "auto", "fruehling", "sommer", "herbst", "winter", "neujahr" };
            string[] names = { "Wie draußen", "Frühling", "Sommer", "Herbst", "Winter", "Neujahr" };
            for (int i = 0; i < ids.Length; i++)
            {
                int n = i;
                UIFactory.Button(f, s.season == ids[i] ? "ui_btn_green" : "ui_btn_wood", names[i], -555 + i * 222, -42, 212, 74, () => { s.season = ids[n]; Changed(); Refresh(); }, 27);
            }

            RectTransform g = Row("Heikes Geburtstag", s.birthDay > 0 ? CalendarSystem.DateText(s.birthDay, s.birthMonth) + ". Das ganze Tal feiert mit!" : "Verrate ihn, dann feiert das ganze Tal mit dir");
            UIFactory.Button(g, "ui_btn_wood", s.birthDay > 0 ? "Ändern" : "Eintragen", 510, 0, 260, 76, () => BirthdayUI.Instance.Open(), 29);

            RectTransform b = Row("Hof sichern oder umziehen", "Mit diesem Code nimmst du deinen Hof auf ein neues Handy mit.", 300);
            code = UIFactory.Input(b, "Sicherungscode hier einfügen", 0, 4, 1280, 96, null, true);
            UIFactory.Button(b, "ui_btn_gold", "Code kopieren", -420, -96, 380, 80, () =>
            {
                string t = SaveManager.ExportCode(GameManager.Save);
                GUIUtility.systemCopyBuffer = t;
                EventBus.RaiseToast("Der Sicherungscode ist kopiert. Schick ihn dir am besten selbst als Nachricht.", "icon_haken");
            }, 30);
            UIFactory.Button(b, "ui_btn_wood", "Einfügen", 0, -96, 300, 80, () => code.text = GUIUtility.systemCopyBuffer, 30);
            UIFactory.Button(b, "ui_btn_green", "Hof laden", 420, -96, 380, 80, Import, 30);

            RectTransform u = Row("Version " + Application.version, "Heikes Märchenhof");
            UIFactory.Button(u, "ui_btn_wood", "Nach Updates sehen", 440, 0, 380, 76, () =>
            {
                if (GitHubUpdateChecker.Instance != null) GitHubUpdateChecker.Instance.Check(true);
            }, 27);
            if (FarmSceneController.Instance != null)
            {
                RectTransform q = Row("Hauptmenü", "Dein Hof wird vorher gespeichert");
                UIFactory.Button(q, "ui_btn_red", "Zum Hauptmenü", 440, 0, 380, 76, () => { Close(); FarmSceneController.Instance.BackToMenu(); }, 28);
            }
            UIFactory.SetHeight(content, y + 10);
        }

        private void Import()
        {
            SaveData d = SaveManager.ImportCode(code.text);
            if (d == null) { EventBus.RaiseToast("Dieser Code ist leider nicht vollständig. Kopier ihn bitte noch einmal ganz.", "icon_brief"); return; }
            ConfirmPopup.Ask("Hof laden?", "Dein jetziger Hof wird durch den gesicherten Hof (Level " + d.level + ") ersetzt.", "icon_haus", "Ja, laden", () =>
            {
                GameManager.ReplaceSave(d);
                CloseAll();
                DialogueSystem.Clear();
                SceneLoader.Load("FarmGameplay");
            });
        }

        protected override void OnClosed() { GameManager.SaveSoon(); }
    }
}
