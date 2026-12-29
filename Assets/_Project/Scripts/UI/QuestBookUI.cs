using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Questbuch mit Geschichte, Bitten, Tagesaufgaben, Jahreszeitenfest, Erfolgen und Rosalies Tagebuch.</summary>
    public class QuestBookUI : UIWindow
    {
        public static QuestBookUI Instance { get; private set; }
        protected override string Title { get { return "Heikes Questbuch"; } }
        protected override Vector2 Size { get { return new Vector2(1660, 930); } }

        private static readonly string[] Tabs = { "Geschichte", "Bitten", "Heute", "Fest", "Erfolge", "Tagebuch", "Augenblicke" };
        private int tab;
        private RectTransform tabRoot, content;
        private ScrollRect scroll;
        private float y;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            tabRoot = UIFactory.Rect("Reiter", frame, 0, 340, 10, 10);
            content = UIFactory.Scroll(frame, 0, -64, 1520, 710, out scroll);
        }

        public void OpenTab(int t) { tab = t; Open(); }

        public override void Refresh()
        {
            UIFactory.Clear(tabRoot);
            for (int i = 0; i < Tabs.Length; i++)
            {
                int n = i;
                Image t = UIFactory.Panel(tabRoot, i == tab ? "ui_tab_on" : "ui_tab", -642 + i * 214, 0, 210, 78);
                var b = t.gameObject.AddComponent<Button>();
                b.targetGraphic = t;
                t.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => { tab = n; Refresh(); scroll.verticalNormalizedPosition = 1f; });
                TextMeshProUGUI l = UIFactory.Text(t.transform, Tabs[i], 0, 0, 194, 50, 27, TextAlignmentOptions.Center, true);
                if (i != tab) l.color = UIFactory.Cream;
                if (Hint(i)) UIFactory.Image("Hinweis", t.transform, "ui_badge", 88, 28, 34, 34);
            }
            UIFactory.Clear(content);
            y = 8;
            switch (tab)
            {
                case 0: Story(); break;
                case 1: Side(); break;
                case 2: Daily(); break;
                case 3: Season(); break;
                case 4: Achievements(); break;
                case 5: Diary(); break;
                default: Moments(); break;
            }
            UIFactory.SetHeight(content, y + 10);
        }

        private static bool Hint(int t)
        {
            SaveData s = GameManager.Save;
            if (t == 1) return s.sideQuests.Exists(q => q.finished);
            if (t == 2) return s.daily.Exists(d => !d.claimed && d.progress >= d.goal.amount);
            if (t == 4) return AchievementSystem.AnyClaimable;
            if (t != 3) return false;
            SeasonEventData e = SeasonEventSystem.Current;
            EventState st = SeasonEventSystem.State;
            for (int i = 0; i < e.tasks.Count; i++) if (st.progress[i] >= e.tasks[i].goal.amount && !st.claimed.Contains(i)) return true;
            return false;
        }

        private RectTransform Card(float height, bool special = false)
        {
            Image c = UIFactory.Panel(content, special ? "ui_card_sel" : "ui_card", 0, 0, 1500, height, false);
            UIFactory.Top(c.rectTransform, 0, y);
            y += height + 12;
            // Koordinaten zählen ab der Kartenmitte
            return UIFactory.Rect("Mitte", c.transform, 0, 0, 10, 10);
        }

        private void Reward(Transform c, float x, float yy, int taler, int stars, int ep)
        {
            if (taler > 0) { UIFactory.Price(c, taler, 0, x, yy, 30); x += 190; }
            if (stars > 0) { UIFactory.Price(c, 0, stars, x, yy, 30); x += 160; }
            if (ep > 0) UIFactory.Text(c, UIFactory.Number(ep) + " EP", x, yy, 150, 40, 28).color = UIFactory.Good;
        }

        private void Story()
        {
            ChapterData c = QuestManager.Chapter;
            if (c == null)
            {
                RectTransform e = Card(260, true);
                UIFactory.Image("Bild", e, "portrait_rosalie_geruehrt", -600, 0, 210, 230);
                UIFactory.Text(e, "Das Geheimnis des Erdbeertals ist gelüftet.\nAls Hüterin des Sternensees schreibst du jetzt deine eigene Geschichte weiter.", 100, 0, 1100, 180, 34);
            }
            else
            {
                QuestData q = QuestManager.Main;
                RectTransform h = Card(110, true);
                UIFactory.Text(h, "Kapitel " + c.number + ": " + c.title, 0, 14, 1400, 56, 40, TextAlignmentOptions.Center, true);
                UIFactory.Text(h, q == null ? "Beginnt mit Level " + c.level : "Aufgabe " + (GameManager.Save.questIndex + 1) + " von " + c.quests.Count, 0, -28, 1300, 36, 25).color = UIFactory.InkSoft;
                if (q != null)
                {
                    RectTransform k = Card(180 + q.goals.Count * 74);
                    float top = 90 + q.goals.Count * 37;
                    UIFactory.Image("Gesicht", k, DialogueUI.Portrait(q.giver, "froehlich"), -628, 0, 190, 210);
                    UIFactory.Text(k, q.title, -80, top - 46, 830, 52, 36, TextAlignmentOptions.Left, true);
                    for (int i = 0; i < q.goals.Count; i++)
                    {
                        float gy = top - 118 - i * 74;
                        int v = QuestManager.Value(q, i);
                        UIFactory.Image("Ziel", k, QuestManager.GoalIcon(q.goals[i]), -462, gy, 66, 66);
                        UIFactory.Text(k, QuestManager.Describe(q.goals[i]), -140, gy, 560, 52, 29, TextAlignmentOptions.Left);
                        UIFactory.Bar b = UIFactory.Progress(k, 380, gy, 360, 42);
                        b.Set(v / (float)q.goals[i].amount, UIFactory.Number(v) + " / " + UIFactory.Number(q.goals[i].amount));
                        if (v >= q.goals[i].amount) UIFactory.Image("Haken", k, "icon_haken", 610, gy, 60, 60);
                    }
                    Reward(k, -400, -top + 44, q.taler, q.stars, q.ep);
                }
            }
            for (int i = Mathf.Min(GameManager.Save.chapter - 2, GameDatabase.Story.chapters.Count - 1); i >= 0; i--)
            {
                ChapterData o = GameDatabase.Story.chapters[i];
                RectTransform r = Card(96);
                UIFactory.Image("Haken", r, "icon_haken", -690, 0, 60, 60);
                UIFactory.Text(r, "Kapitel " + o.number + ": " + o.title, -120, 0, 1000, 54, 31, TextAlignmentOptions.Left, true);
                UIFactory.Button(r, "ui_btn_wood", "Nachlesen", 600, 0, 230, 70, () =>
                {
                    Close();
                    var all = new List<DialogueLine>(o.intro);
                    foreach (QuestData q in o.quests) { all.AddRange(q.start); all.AddRange(q.done); }
                    all.AddRange(o.outro);
                    DialogueSystem.Play(o.title, all);
                }, 27);
            }
        }

        private void Side()
        {
            List<SideQuestState> list = GameManager.Save.sideQuests;
            if (list.Count == 0)
            {
                RectTransform e = Card(220);
                UIFactory.Image("Bild", e, "portrait_puenktchen_neugierig", -600, 0, 190, 200);
                UIFactory.Text(e, "Gerade braucht niemand etwas. Pünktchen sagt dir Bescheid, sobald jemand eine Bitte hat!", 100, 0, 1050, 140, 33);
            }
            foreach (SideQuestState st in list)
            {
                SideQuestState q = st;
                RectTransform k = Card(230, q.finished);
                UIFactory.Image("Gesicht", k, "portrait_" + q.giver + (q.finished ? "_geruehrt" : "_neugierig"), -640, 0, 180, 200);
                UIFactory.Text(k, q.title, -110, 76, 800, 48, 34, TextAlignmentOptions.Left, true);
                UIFactory.Text(k, q.finished ? q.done : q.start, -110, 16, 800, 78, 24, TextAlignmentOptions.TopLeft).color = UIFactory.InkSoft;
                UIFactory.Image("Ziel", k, QuestManager.GoalIcon(q.goal), -482, -64, 60, 60);
                UIFactory.Text(k, QuestManager.Describe(q.goal), -180, -64, 520, 48, 28, TextAlignmentOptions.Left);
                UIFactory.Bar b = UIFactory.Progress(k, 250, -64, 280, 40);
                b.Set(q.progress / (float)q.goal.amount, q.progress + " / " + q.goal.amount);
                Reward(k, 450, 70, q.taler, 0, q.ep);
                Button c = UIFactory.Button(k, "ui_btn_green", "Übergeben", 580, -50, 270, 88, () => { if (QuestManager.ClaimSide(q)) { AudioManager.Play("quest"); Refresh(); } }, 32);
                c.interactable = q.finished;
            }
        }

        private void Daily()
        {
            foreach (DailyTaskState ds in GameManager.Save.daily)
            {
                DailyTaskState d = ds;
                bool done = d.progress >= d.goal.amount;
                RectTransform k = Card(150, done && !d.claimed);
                UIFactory.Image("Ziel", k, QuestManager.GoalIcon(d.goal), -670, 0, 96, 96);
                UIFactory.Text(k, d.text, -270, 24, 660, 60, 31, TextAlignmentOptions.Left, true);
                UIFactory.Progress(k, -350, -36, 500, 40).Set(d.progress / (float)d.goal.amount, d.progress + " / " + d.goal.amount);
                Reward(k, 190, 0, d.taler, 0, d.ep);
                Button b = UIFactory.Button(k, d.claimed ? "ui_btn_grey" : "ui_btn_green", d.claimed ? "Erledigt" : "Abholen", 610, 0, 230, 84, () => { if (QuestManager.ClaimDaily(d)) { AudioManager.Play("taler"); Refresh(); } }, 30);
                b.interactable = done && !d.claimed;
            }
            RectTransform t = Card(96);
            UIFactory.Text(t, "Morgen warten neue Aufgaben. Wenn du mal keine Zeit hast, ist das überhaupt nicht schlimm.", 0, 0, 1400, 60, 27).color = UIFactory.InkSoft;
        }

        private void Season()
        {
            SeasonEventData e = SeasonEventSystem.Current;
            EventState st = SeasonEventSystem.State;
            RectTransform h = Card(150, true);
            UIFactory.Image("Fest", h, "icon_fest", -660, 0, 110, 110);
            UIFactory.Text(h, e.name, -60, 34, 1000, 56, 42, TextAlignmentOptions.Center, true);
            UIFactory.Text(h, e.text, -60, -28, 1000, 54, 27);
            UIFactory.Button(h, "ui_btn_wood", "Brief lesen", 600, 0, 240, 78, () => LetterUI.Show(e.letter), 28);
            for (int i = 0; i < e.tasks.Count; i++)
            {
                int n = i;
                EventTask t = e.tasks[i];
                bool open = SeasonEventSystem.Unlocked(t);
                int v = Mathf.Min(st.progress[i], t.goal.amount);
                bool claimed = st.claimed.Contains(i);
                RectTransform k = Card(134, v >= t.goal.amount && !claimed);
                UIFactory.Image("Ziel", k, QuestManager.GoalIcon(t.goal), -670, 0, 90, 90);
                UIFactory.Text(k, t.title, -300, 24, 600, 48, 31, TextAlignmentOptions.Left, true);
                UIFactory.Text(k, open ? QuestManager.Describe(t.goal) : "Kommt, sobald dein Hof ein bisschen größer ist", -300, -24, 600, 42, 25, TextAlignmentOptions.Left).color = UIFactory.InkSoft;
                UIFactory.Progress(k, 170, 0, 300, 42).Set(v / (float)t.goal.amount, v + " / " + t.goal.amount);
                Reward(k, 420, 0, 0, t.stars, 0);
                Button b = UIFactory.Button(k, claimed ? "ui_btn_grey" : "ui_btn_green", claimed ? "Erledigt" : "Abholen", 620, 0, 220, 80, () => { if (SeasonEventSystem.Claim(n)) { AudioManager.Play("quest"); Refresh(); } }, 29);
                b.interactable = v >= t.goal.amount && !claimed;
            }
        }

        private void Achievements()
        {
            foreach (AchievementData ad in GameDatabase.Achievements.achievements)
            {
                AchievementData a = ad;
                int step = AchievementSystem.Claimed(a.id);
                bool all = step >= a.steps.Count;
                int goal = a.steps[Mathf.Min(step, a.steps.Count - 1)];
                int v = AchievementSystem.Value(a);
                RectTransform k = Card(126, AchievementSystem.CanClaim(a));
                UIFactory.Image("Pokal", k, "icon_erfolg", -680, 0, 88, 88);
                UIFactory.Text(k, a.name, -330, 24, 560, 48, 31, TextAlignmentOptions.Left, true);
                UIFactory.Text(k, string.Format(a.text, UIFactory.Number(goal)), -330, -24, 560, 42, 25, TextAlignmentOptions.Left).color = UIFactory.InkSoft;
                for (int i = 0; i < a.steps.Count; i++)
                {
                    Image s = UIFactory.Image("Stufe", k, "icon_stern", (a.steps.Count > 4 ? -16 : 0) + i * 46, 0, 42, 42);
                    if (i >= step) s.color = new Color(0.45f, 0.36f, 0.3f, 0.35f);
                }
                UIFactory.Progress(k, 330, 0, 280, 42, "ui_bar_fill_gold").Set(v / (float)goal, UIFactory.Number(Mathf.Min(v, goal)) + " / " + UIFactory.Number(goal));
                Button b = UIFactory.Button(k, all ? "ui_btn_grey" : "ui_btn_gold", all ? "Meisterlich" : "Abholen", 610, 0, 240, 80, () => { if (AchievementSystem.Claim(a)) { AudioManager.Play("quest"); Refresh(); } }, 29);
                b.interactable = AchievementSystem.CanClaim(a);
            }
        }

        private void Moments()
        {
            List<string> seen = GameManager.Save.moments;
            RectTransform h = Card(110, true);
            UIFactory.Image("Herz", h, "icon_herz", -670, 0, 84, 84);
            UIFactory.Text(h, "Kleine Hofgeschichten: " + seen.Count + " von " + GameDatabase.Moments.moments.Count, 0, 16, 1000, 50, 34, TextAlignmentOptions.Center, true);
            UIFactory.Text(h, "Sie passieren ganz von allein, während du auf dem Hof bist.", 0, -26, 1000, 36, 24).color = UIFactory.InkSoft;
            for (int i = seen.Count - 1; i >= 0; i--)
            {
                MomentData m = GameDatabase.Moments.moments.Find(x => x.id == seen[i]);
                if (m == null) continue;
                List<DialogueLine> lines = MomentSystem.Lines(m);
                DialogueLine first = lines.Find(l => l.speaker != "erzaehler" && l.speaker != "heike") ?? lines[0];
                RectTransform k = Card(130);
                UIFactory.Image("Gesicht", k, first.speaker == "erzaehler" ? "ani_" + m.pets[0] + "_1" : "portrait_" + first.speaker + "_froehlich", -672, 2, 110, 110);
                UIFactory.Text(k, m.title, -80, 24, 1040, 46, 32, TextAlignmentOptions.Left, true);
                UIFactory.Text(k, lines[0].text, -80, -24, 1040, 40, 24, TextAlignmentOptions.Left).color = UIFactory.InkSoft;
                UIFactory.Button(k, "ui_btn_gold", "Noch einmal", 600, 0, 250, 76, () => { Close(); DialogueSystem.Play(m.title, lines); }, 28);
            }
        }

        private void Diary()
        {
            int have = GameManager.Save.diaryPages;
            List<DiaryPage> pages = GameDatabase.Diary.pages;
            RectTransform h = Card(110, true);
            UIFactory.Image("Buch", h, "item_tagebuch", -670, 0, 96, 96);
            UIFactory.Text(h, "Seiten gefunden: " + have + " von " + pages.Count, 0, 16, 1000, 50, 34, TextAlignmentOptions.Center, true);
            UIFactory.Text(h, "Beim Aufräumen und Freilegen tauchen immer neue Seiten auf.", 0, -26, 1000, 36, 24).color = UIFactory.InkSoft;
            for (int i = have - 1; i >= 0; i--)
            {
                RectTransform k = Card(200);
                UIFactory.Text(k, pages[i].title, 0, 66, 1380, 46, 33, TextAlignmentOptions.Left, true);
                UIFactory.Text(k, pages[i].text, 0, -26, 1380, 126, 27, TextAlignmentOptions.TopLeft);
            }
        }
    }
}
