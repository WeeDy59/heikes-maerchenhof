using System;
using TMPro;
using UnityEngine;
using UnityEngine.UI;
using Random = UnityEngine.Random;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Tafel im Hauptmenü: zählt im Dezember bis Neujahr und danach, wie lange das Neujahrsfest noch dauert.
    /// Den Rest des Jahres ist sie unsichtbar. Beginn und Ende des Festes stehen in den Festdaten.
    /// </summary>
    public class NewYearBoard : MonoBehaviour
    {
        private readonly TextMeshProUGUI[] numbers = new TextMeshProUGUI[4], names = new TextMeshProUGUI[4];
        private readonly Transform[] cards = new Transform[4];
        private readonly int[] shown = { -1, -1, -1, -1 };
        private static readonly string[] One = { "Tag", "Stunde", "Minute", "Sekunde" }, Many = { "Tage", "Stunden", "Minuten", "Sekunden" };
        private RectTransform board;
        private TextMeshProUGUI title, note;
        private MenuFireworks sky;
        private long last = -1;
        private bool started, wasAfter;

        public static NewYearBoard Create(Transform parent, MenuFireworks sky)
        {
            var b = UIFactory.Rect("Neujahrstafel", parent, 1290, -178, 660, 300).gameObject.AddComponent<NewYearBoard>();
            UIFactory.Anchor((RectTransform)b.transform, 0f, 1f);
            b.sky = sky;
            b.Build();
            return b;
        }

        /// <summary>Worauf gerade gezählt wird. Falsch, wenn weder Dezember noch Neujahrsfest ist.</summary>
        public static bool Target(DateTime now, out DateTime goal, out bool after)
        {
            goal = now;
            after = false;
            if (now.Month == 12) { goal = new DateTime(now.Year + 1, 1, 1); return true; }
            SeasonEventData e = GameDatabase.Events.events.Find(x => x.id == "neujahr");
            if (e == null || now.Month != 1 || !SeasonEventSystem.NewYear) return false;
            goal = new DateTime(now.Year, e.to / 100, e.to % 100).AddDays(1);
            after = true;
            return now < goal;
        }

        private static string Note(bool after)
        {
            if (after) return "So lange feiern wir auf dem Hof noch weiter.";
            if (SeasonEventSystem.NewYear) return "Auf dem Hof wird schon gefeiert!";
            SeasonEventData e = GameDatabase.Events.events.Find(x => x.id == "neujahr");
            if (e != null && GameManager.Save.settings.season == "auto") return "Das Neujahrsfest beginnt am " + e.from % 100 + ". Dezember.";
            return "Noch ein bisschen Geduld!";
        }

        private void Build()
        {
            board = UIFactory.Stretch("Tafel", transform);
            UIFactory.Panel(board, "ui_panel", 0, -30, 640, 294, false);
            for (int i = 0; i < 4; i++)
            {
                float x = (i - 1.5f) * 136f;
                Image card = UIFactory.Panel(board, "ui_card", x, 12, 124, 100, false);
                cards[i] = card.transform;
                numbers[i] = UIFactory.Text(card.transform, "", 0, 4, 116, 84, 58, TextAlignmentOptions.Center, true);
                numbers[i].color = UIFactory.Bad;
                names[i] = UIFactory.Text(board, "", x, -54, 134, 34, 24);
            }
            note = UIFactory.Text(board, "", 0, -98, 540, 38, 25);
            note.color = UIFactory.InkSoft;
            Image ribbon = UIFactory.Image("Band", board, "ui_ribbon", 0, 108, 520, 106, true);
            title = UIFactory.Text(ribbon.transform, "", 0, 9, 390, 60, 35, TextAlignmentOptions.Center, true);
            title.color = UIFactory.Cream;
            title.textWrappingMode = TextWrappingModes.NoWrap;
            UIFactory.Image("Schweinchen", board, "deco_gluecksschwein", 322, -150, 190, 114);
            Refresh();
        }

        private void Update() { if (GameTime.Now != last) Refresh(); }

        private void Refresh()
        {
            if (!GameManager.Ready) { board.gameObject.SetActive(false); return; }
            last = GameTime.Now;
            DateTime now = GameTime.LocalNow, goal;
            bool after;
            bool visible = Target(now, out goal, out after);
            if (board.gameObject.activeSelf != visible) board.gameObject.SetActive(visible);
            if (sky != null) sky.Active = SeasonEventSystem.NewYear && (now.Month == 12 || now.Month == 1);
            if (!visible) return;
            string head = after ? "Frohes neues Jahr " + now.Year + "!" : "Bis zum neuen Jahr";
            if (title.text != head) title.text = head;
            string line = Note(after);
            if (note.text != line) note.text = line;
            TimeSpan left = goal - now;
            int[] v = { left.Days, left.Hours, left.Minutes, left.Seconds };
            for (int i = 0; i < 4; i++)
            {
                if (shown[i] == v[i]) continue;
                shown[i] = v[i];
                numbers[i].text = v[i].ToString();
                names[i].text = v[i] == 1 ? One[i] : Many[i];
            }
            if (!after && left.TotalSeconds <= 10.5) CozyTween.Pop(cards[3], 1.25f, 0.4f);
            // Genau um Mitternacht im Menü: Das ganze Tal jubelt.
            if (started && after && !wasAfter)
            {
                CozyTween.Pop(board, 0.8f, 0.6f);
                if (sky != null) sky.Party();
                AudioManager.Play("level");
                EventBus.RaiseToast("Es ist Mitternacht. Ein frohes neues Jahr " + now.Year + "!", "icon_fest");
            }
            wasAfter = after;
            started = true;
        }
    }

    /// <summary>Stilles Feuerwerk am Himmel des Hauptmenüs. Alle Funken werden einmal angelegt und immer wieder benutzt.</summary>
    public class MenuFireworks : MonoBehaviour
    {
        private const int Sparks = 26, Shells = 4;

        private class Shell
        {
            public RectTransform[] Dots = new RectTransform[Sparks];
            public Image[] Images = new Image[Sparks];
            public Vector2[] Speed = new Vector2[Sparks];
            public Image Rocket, Flash;
            public Vector2 From, To;
            public float Time = -1f, Size;
            public bool Burst, Loud;
        }

        private static readonly Color[] Colors = { new Color(1f, 0.42f, 0.45f), new Color(1f, 0.83f, 0.38f), new Color(0.55f, 0.92f, 0.60f), new Color(0.56f, 0.80f, 1f), new Color(0.88f, 0.62f, 1f), new Color(1f, 0.65f, 0.85f) };
        private readonly Shell[] shells = new Shell[Shells];
        private float next = 1.2f, party;

        /// <summary>Nur zum Neujahrsfest steigen Raketen auf.</summary>
        public bool Active;

        public static MenuFireworks Create(Transform parent)
        {
            RectTransform r = UIFactory.Stretch("Feuerwerk", parent);
            // Eigene Zeichenfläche: Fliegende Funken sollen nicht die ganze Oberfläche neu berechnen lassen.
            r.gameObject.AddComponent<Canvas>();
            var f = r.gameObject.AddComponent<MenuFireworks>();
            for (int i = 0; i < Shells; i++)
            {
                var s = new Shell { Flash = UIFactory.Image("Blitz", r, "fx_schnee", 0, 0, 420, 420), Rocket = UIFactory.Image("Rakete", r, "fx_schnee", 0, 0, 22, 34) };
                s.Rocket.preserveAspect = false;
                s.Flash.gameObject.SetActive(false);
                s.Rocket.gameObject.SetActive(false);
                for (int k = 0; k < Sparks; k++)
                {
                    s.Images[k] = UIFactory.Image("Funke", r, "fx_schnee", 0, 0, 34, 34);
                    s.Dots[k] = s.Images[k].rectTransform;
                    s.Images[k].gameObject.SetActive(false);
                }
                f.shells[i] = s;
            }
            return f;
        }

        /// <summary>Mitternacht: zwölf Sekunden lang Rakete auf Rakete, diesmal auch mit Ton.</summary>
        public void Party() { party = 12f; next = 0f; }

        private void Launch()
        {
            Shell s = Array.Find(shells, x => x.Time < 0f);
            if (s == null) return;
            Rect area = ((RectTransform)transform).rect;
            // Am freien Himmel: meist rechts über der Mühle, sonst zwischen Schild und Tafel.
            float x = (Random.value < 0.7f ? Random.Range(0.21f, 0.45f) : Random.Range(-0.14f, -0.11f)) * area.width;
            s.To = new Vector2(x, Random.Range(0.24f, 0.44f) * area.height);
            s.From = new Vector2(x + Random.Range(-60f, 60f), 0.12f * area.height);
            s.Size = Random.Range(0.75f, 1.2f);
            s.Time = 0f;
            s.Burst = false;
            s.Loud = party > 0f;
            s.Rocket.color = Colors[1];
            s.Rocket.gameObject.SetActive(true);
            if (s.Loud) AudioManager.Play("rakete", Random.Range(0.9f, 1.15f));
        }

        private void Explode(Shell s)
        {
            s.Burst = true;
            s.Time = 0f;
            s.Rocket.gameObject.SetActive(false);
            Color a = Colors[Random.Range(0, Colors.Length)], b = Colors[Random.Range(0, Colors.Length)];
            bool heart = Random.value < 0.25f;
            for (int k = 0; k < Sparks; k++)
            {
                float w = k * 6.2832f / Sparks;
                float reach = 1f;
                Vector2 d = new Vector2(Mathf.Cos(w), Mathf.Sin(w));
                if (heart)
                {
                    float n = Mathf.Sin(w);
                    d = new Vector2(n * n * n, (13f * Mathf.Cos(w) - 5f * Mathf.Cos(2f * w) - 2f * Mathf.Cos(3f * w) - Mathf.Cos(4f * w)) / 16f);
                }
                else reach = k % 3 == 0 ? 0.55f : 1f;
                s.Speed[k] = d * reach * 165f * s.Size;
                s.Images[k].color = heart ? Colors[0] : k % 3 == 0 ? b : a;
                s.Images[k].gameObject.SetActive(true);
            }
            s.Flash.color = Color.Lerp(a, Color.white, 0.5f);
            s.Flash.rectTransform.anchoredPosition = s.To;
            s.Flash.gameObject.SetActive(true);
            if (s.Loud) AudioManager.Play("feuerwerk", Random.Range(0.85f, 1.2f));
        }

        private void Update()
        {
            float dt = Mathf.Min(Time.deltaTime, 0.05f);
            if (party > 0f) party -= dt;
            next -= dt;
            if (next <= 0f)
            {
                next = party > 0f ? Random.Range(0.35f, 0.7f) : Random.Range(1.8f, 4.2f);
                if (Active || party > 0f) Launch();
            }
            foreach (Shell s in shells) if (s.Time >= 0f) Move(s, dt);
        }

        private void Move(Shell s, float dt)
        {
            s.Time += dt;
            if (!s.Burst)
            {
                float t = Mathf.Clamp01(s.Time / 0.8f);
                s.Rocket.rectTransform.anchoredPosition = Vector2.Lerp(s.From, s.To, 1f - (1f - t) * (1f - t));
                if (t >= 1f) Explode(s);
                return;
            }
            const float life = 1.6f;
            float p = Mathf.Clamp01(s.Time / life);
            float spread = 1f - (1f - p) * (1f - p) * (1f - p);
            float alpha = p < 0.45f ? 1f : 1f - (p - 0.45f) / 0.55f;
            for (int k = 0; k < Sparks; k++)
            {
                s.Dots[k].anchoredPosition = s.To + s.Speed[k] * spread + new Vector2(0f, -70f * p * p);
                s.Dots[k].localScale = Vector3.one * (1.1f - 0.5f * p);
                Color c = s.Images[k].color;
                c.a = alpha;
                s.Images[k].color = c;
            }
            Color f = s.Flash.color;
            f.a = 0.55f * Mathf.Clamp01(1f - s.Time / 0.35f);
            s.Flash.color = f;
            if (p < 1f) return;
            s.Time = -1f;
            s.Flash.gameObject.SetActive(false);
            foreach (Image i in s.Images) i.gameObject.SetActive(false);
        }
    }
}
