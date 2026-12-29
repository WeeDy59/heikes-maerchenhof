using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Helferbuch: Helfer einstellen, Stunden bezahlen, Pausen und Saatgut festlegen – und die Hausgenossen Hund und Katze.</summary>
    public class HelferUI : UIWindow
    {
        public static HelferUI Instance { get; private set; }
        protected override string Title { get { return "Helfer auf dem Hof"; } }
        protected override Vector2 Size { get { return new Vector2(1660, 930); } }

        private RectTransform content, side;
        private ScrollRect scroll;
        private string selected = "knut";
        private string shownLeft = "";

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            content = UIFactory.Scroll(frame, -500, -34, 580, 760, out scroll);
            side = UIFactory.Rect("Helfer", frame, 290, -34, 960, 760);
        }

        public void OpenFor(string id) { selected = id; Open(); }

        public override void Refresh()
        {
            UIFactory.Clear(content);
            float y = 4;
            foreach (HelperData h in GameDatabase.Helpers.helpers)
            {
                HelperState s = HelperSystem.State(h.id);
                bool open = HelperSystem.IsUnlocked(h);
                Image card = Card(h.id, open, "portrait_" + h.id + "_froehlich", h.name, y);
                string line = !open ? "Ab Level " + h.level : s == null ? HelperSystem.SkillText(h) : s.paused ? "Macht gerade Pause" : HelperSystem.Works(s) ? "Noch " + HelperSystem.TimeText(s) : "Hat gerade Feierabend";
                TextMeshProUGUI t = UIFactory.Text(card.transform, line, 62, -28, 370, 42, 24, TextAlignmentOptions.Left);
                t.color = s != null && !HelperSystem.Works(s) && !s.paused ? UIFactory.Bad : s != null ? UIFactory.Good : UIFactory.InkSoft;
                y += 138;
            }
            foreach (PetData p in GameDatabase.Pets.pets)
            {
                PetState s = PetSystem.State(p.id);
                Image card = Card(p.id, s != null, "ani_" + p.id + "_0", s != null ? PetSystem.Name(p.id) : "Wer kommt denn da?", y);
                UIFactory.Text(card.transform, s != null ? s.cuddles + "x gestreichelt" : "Ab Level " + p.level, 62, -28, 370, 42, 24, TextAlignmentOptions.Left).color = UIFactory.InkSoft;
                y += 138;
            }
            UIFactory.SetHeight(content, y + 6);
            Side();
        }

        private Image Card(string id, bool open, string picture, string name, float y)
        {
            Image card = UIFactory.Panel(content, id == selected ? "ui_card_sel" : open ? "ui_card" : "ui_card_dark", 0, 0, 560, 130);
            UIFactory.Top(card.rectTransform, 0, y);
            Image face = UIFactory.Image("Gesicht", card.transform, picture, -208, 3, 116, 116);
            if (!open) face.color = new Color(0.25f, 0.18f, 0.16f, 0.55f);
            UIFactory.Text(card.transform, name, 62, 24, 370, 46, 32, TextAlignmentOptions.Left, true);
            var b = card.gameObject.AddComponent<Button>();
            b.targetGraphic = card;
            card.gameObject.AddComponent<CozyButton>();
            b.onClick.AddListener(() => { selected = id; Refresh(); });
            return card;
        }

        private void Side()
        {
            UIFactory.Clear(side);
            UIFactory.Panel(side, "ui_card", 0, 0, 970, 760, false);
            HelperData h = GameDatabase.Helper(selected);
            if (h != null) Helper(h); else Pet(GameDatabase.Pet(selected));
        }

        // ------------------------------------------------------------------ Helfer

        private void Helper(HelperData h)
        {
            HelperState s = HelperSystem.State(h.id);
            bool open = HelperSystem.IsUnlocked(h);
            Image face = UIFactory.Image("Bild", side, "portrait_" + h.id + (open ? s != null && HelperSystem.Works(s) ? "_stolz" : "_froehlich" : "_neugierig"), -310, 170, 310, 350);
            if (!open) face.color = new Color(0.25f, 0.18f, 0.16f, 0.55f);
            UIFactory.Text(side, h.name, 160, 312, 560, 60, 44, TextAlignmentOptions.Center, true);
            UIFactory.Text(side, h.text, 160, 232, 580, 84, 28).color = UIFactory.InkSoft;
            float w = h.skills.Count == 1 && h.skills[0] == "tiere" ? 470 : 184;
            for (int i = 0; i < h.skills.Count; i++)
            {
                Image chip = UIFactory.Panel(side, "ui_card_sel", 160 + (i - (h.skills.Count - 1) * 0.5f) * (w + 12), 146, w, 66, false);
                UIFactory.Image("Symbol", chip.transform, HelperSystem.SkillIcon(h.skills[i]), -w * 0.5f + 36, 0, 48, 48);
                UIFactory.Text(chip.transform, HelperSystem.SkillName(h.skills[i]), 26, 1, w - 76, 44, 25);
            }
            if (!open)
            {
                UIFactory.Text(side, h.name + " hilft dir gern, sobald du Level " + h.level + " erreicht hast.", 0, -140, 820, 120, 34);
                return;
            }
            int left = HelperSystem.Left(s);
            shownLeft = HelperSystem.TimeText(s);
            UIFactory.Bar bar = UIFactory.Progress(side, 160, 78, 540, 48, "ui_bar_fill", 25);
            bar.Set(left / (float)HelperSystem.MaxSeconds, left > 0 ? "Noch " + shownLeft + " bezahlt" : s == null ? "Noch nicht eingestellt" : "Feierabend");
            if (s != null)
            {
                UIFactory.Text(side, "Schon " + UIFactory.Number(s.done) + "x mit angepackt", 18, 22, 310, 40, 23).color = UIFactory.InkSoft;
                if (left > 0) UIFactory.Button(side, s.paused ? "ui_btn_green" : "ui_btn_wood", s.paused ? "Weiterarbeiten" : "Pause machen", 320, 18, 270, 66, () => { HelperSystem.TogglePause(s); Refresh(); }, 26);
            }
            UIFactory.Text(side, s == null ? "Mit dem ersten Lohn fängt " + h.name + " gleich an:" : "Wie lange soll " + h.name + " helfen?", 0, -44, 860, 46, 29, TextAlignmentOptions.Center, true);
            for (int i = 0; i < HelperSystem.Hours.Length; i++)
            {
                int pack = i;
                float x = -306 + i * 306;
                Image c = UIFactory.Panel(side, "ui_card_sel", x, -148, 290, 154, false);
                UIFactory.Text(c.transform, HelperSystem.Hours[i] + " Stunden", 0, 44, 260, 44, 28, TextAlignmentOptions.Center, true);
                string why = HelperSystem.WhyNot(h, i);
                Button b = UIFactory.Button(c.transform, why.Length == 0 ? "ui_btn_gold" : "ui_btn_grey", UIFactory.Number(HelperSystem.Wage(h, i)), 0, -26, 240, 78, () => Hire(h, pack), 34, "icon_taler");
                b.interactable = why.Length == 0;
            }
            if (h.skills.Contains("saeen")) SeedRow();
            else UIFactory.Text(side, h.skills.Contains("tiere") ? "Futter nimmt sich " + h.name + " aus deiner Scheune. Ist keins da, bleibt der Trog leer." : "In der Pause bleibt die Uhr stehen, und keine bezahlte Minute geht verloren.", 0, -272, 860, 60, 25).color = UIFactory.InkSoft;
            UIFactory.Text(side, "Die Zeit läuft auch weiter, wenn du das Spiel schließt, und die Arbeit auch.", 0, -340, 860, 44, 25).color = UIFactory.InkSoft;
        }

        private void Hire(HelperData h, int pack)
        {
            bool first = !HelperSystem.IsHired(h.id);
            if (!HelperSystem.Hire(h, pack)) return;
            AudioManager.Play("taler");
            if (first)
            {
                Close();
                DialogueSystem.Play(h.name + " packt mit an", h.hello);
                return;
            }
            Refresh();
        }

        /// <summary>Was die Helfer aussäen: dasselbe wie zuletzt oder überall eine Lieblingssorte.</summary>
        private void SeedRow()
        {
            string now = GameManager.Save.helperCrop;
            Image row = UIFactory.Panel(side, "ui_card_sel", 0, -274, 900, 84, false);
            UIFactory.Text(row.transform, "Gesät wird:", -330, 0, 200, 46, 27, TextAlignmentOptions.Left, true);
            UIFactory.Image("Saat", row.transform, now.Length > 0 ? "item_" + now : "icon_saat", -90, 0, 68, 66);
            UIFactory.Text(row.transform, now.Length > 0 ? GameDatabase.Crop(now).name : "Dasselbe wie zuletzt", 110, 0, 320, 60, 27, TextAlignmentOptions.Left);
            UIFactory.Round(row.transform, "wood", "icon_minus", 320, 0, 74, () => NextSeed(-1));
            UIFactory.Round(row.transform, "wood", "icon_plus", 402, 0, 74, () => NextSeed(1));
        }

        private void NextSeed(int dir)
        {
            var list = new List<string> { "" };
            foreach (CropData c in GameDatabase.Crops.crops) if (!c.storyOnly && CropSystem.IsUnlocked(c)) list.Add(c.id);
            int i = Mathf.Max(0, list.IndexOf(GameManager.Save.helperCrop)) + dir;
            GameManager.Save.helperCrop = list[(i + list.Count) % list.Count];
            GameManager.SaveSoon();
            Refresh();
        }

        // ------------------------------------------------------------------ Hund und Katze

        private void Pet(PetData p)
        {
            if (p == null) return;
            PetState s = PetSystem.State(p.id);
            Image pic = UIFactory.Image("Bild", side, "ani_" + p.id + "_" + (s != null ? 1 : 0), -240, 130, 420, 400);
            if (s == null)
            {
                pic.color = new Color(0.25f, 0.18f, 0.16f, 0.55f);
                UIFactory.Text(side, "Mit Level " + p.level + " klopft jemand mit vier Pfoten ans Gartentor.", 0, -180, 820, 120, 34);
                return;
            }
            UIFactory.Text(side, PetSystem.Name(p.id), 230, 300, 460, 64, 46, TextAlignmentOptions.Center, true);
            UIFactory.Text(side, "Du hast " + PetSystem.Name(p.id) + " schon " + s.cuddles + "x gestreichelt. Einmal am Tag gibt es dafür ein Fundstück.", 230, 200, 440, 120, 27).color = UIFactory.InkSoft;
            UIFactory.Text(side, "Name", 230, 104, 400, 40, 27, TextAlignmentOptions.Center, true);
            TMP_InputField f = UIFactory.Input(side, p.name, 230, 44, 400, 76, null);
            f.text = PetSystem.Name(p.id);
            f.characterLimit = 14;
            f.onEndEdit.AddListener(v =>
            {
                s.name = v.Trim().Replace("<", "").Replace(">", "").Replace("{", "").Replace("}", "");
                GameManager.SaveSoon();
                CozyTween.Delay(this, 0.05f, () => { if (IsOpen) Refresh(); }); // erst, wenn die Tastatur wirklich zu ist
            });
            UIFactory.Text(side, "Begleitet Heike auf Schritt und Tritt", -90, -140, 640, 60, 30, TextAlignmentOptions.Left);
            UIFactory.Switch(side, 340, -140, !s.home, on => { s.home = !on; GameManager.SaveSoon(); });
            UIFactory.Image("Haus", side, "deco_" + p.house, -350, -270, 170, 150);
            UIFactory.Text(side, "Im " + (p.id == "hund" ? "eigenen Häuschen" : "eigenen Körbchen") + " schläft es sich am besten. Du findest es im Laden bei den Dekorationen.", 90, -270, 640, 110, 27).color = UIFactory.InkSoft;
        }

        protected override void SlowTick()
        {
            HelperState s = HelperSystem.State(selected);
            if (s != null && HelperSystem.TimeText(s) != shownLeft) Refresh();
        }
    }
}
