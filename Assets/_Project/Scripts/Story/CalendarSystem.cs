using System;
using System.Collections.Generic;
using UnityEngine;
using Random = UnityEngine.Random;

namespace HeikesMaerchenhof
{
    /// <summary>Besondere Tage im Jahr, Heikes Geburtstag und der Adventskalender. Alles läuft nach dem Kalender des Handys, ganz ohne Internet.</summary>
    public static class CalendarSystem
    {
        public const string Wreath = "deko_adventskranz", Cake = "deko_geburtstagstorte";
        private const string Birthday = "geburtstag";
        private static readonly string[] Months = { "Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember" };

        public class Coming { public string Name, Text; public DateTime Date; public bool Today; }

        // ------------------------------------------------------------------ Kalender

        public static string MonthName(int month) { return Months[Mathf.Clamp(month, 1, 12) - 1]; }
        public static string DateText(int day, int month) { return day + ". " + MonthName(month); }

        /// <summary>Ostersonntag nach der gregorianischen Osterformel.</summary>
        public static DateTime Easter(int year)
        {
            int a = year % 19, b = year / 100, c = year % 100;
            int h = (19 * a + b - b / 4 - (b - (b + 8) / 25 + 1) / 3 + 15) % 30;
            int l = (32 + 2 * (b % 4) + 2 * (c / 4) - h - c % 4) % 7;
            int m = (a + 11 * h + 22 * l) / 451;
            int n = h + l - 7 * m + 114;
            return new DateTime(year, n / 31, n % 31 + 1);
        }

        public static DateTime DateOf(DayData d, int year)
        {
            if (d.easter > -999) return Easter(year).AddDays(d.easter);
            if (d.nth > 0)
            {
                var first = new DateTime(year, d.month, 1);
                return first.AddDays((7 - (int)first.DayOfWeek) % 7 + (d.nth - 1) * 7);
            }
            return new DateTime(year, d.date / 100, d.date % 100);
        }

        private static bool HasBirthday { get { SettingsData s = GameManager.Save.settings; return s.birthDay > 0 && s.birthMonth > 0; } }

        private static DateTime BirthdayOf(int year)
        {
            SettingsData s = GameManager.Save.settings;
            int month = Mathf.Clamp(s.birthMonth, 1, 12);
            return new DateTime(year, month, Mathf.Clamp(s.birthDay, 1, DateTime.DaysInMonth(year, month)));
        }

        private static bool Within(DateTime start, int length) { DateTime now = GameTime.LocalNow.Date; return now >= start && now < start.AddDays(length); }

        /// <summary>Die nächsten Anlässe, sortiert nach Datum.</summary>
        public static List<Coming> Next(int count)
        {
            var list = new List<Coming>();
            DateTime now = GameTime.LocalNow.Date;
            for (int y = now.Year; y <= now.Year + 1; y++)
            {
                foreach (DayData d in GameDatabase.Calendar.days)
                {
                    DateTime at = DateOf(d, y);
                    if (at.AddDays(d.length) > now) list.Add(new Coming { Name = d.name, Text = d.text, Date = at, Today = at <= now });
                }
                if (HasBirthday && BirthdayOf(y) >= now) list.Add(new Coming { Name = "Heikes Geburtstag", Text = "Psst! Das ganze Tal hat etwas vor.", Date = BirthdayOf(y), Today = BirthdayOf(y) == now });
            }
            list.Sort((a, b) => a.Date.CompareTo(b.Date));
            if (list.Count > count) list.RemoveRange(count, list.Count - count);
            return list;
        }

        // ------------------------------------------------------------------ Ablauf

        /// <summary>Feiert, was heute zu feiern ist, sobald gerade nichts anderes ansteht.</summary>
        public static bool Tick()
        {
            SaveData s = GameManager.Save;
            if (s.level < 2 || !s.tutorialDone) return false;
            int year = GameTime.LocalNow.Year;
            if (HasBirthday && Within(BirthdayOf(year), 3) && !Done(Birthday, year)) { Party(year); return true; }
            foreach (DayData d in GameDatabase.Calendar.days)
            {
                if (!Within(DateOf(d, year), d.length) || Done(d.id, year)) continue;
                Celebrate(d, year);
                return true;
            }
            if (AdventSystem.Tick()) return true;
            if (s.birthdayAsked || s.chapter < 4) return false;
            s.birthdayAsked = true;
            if (HasBirthday) return false;
            DialogueSystem.Play("Eine wichtige Frage", new List<DialogueLine>
            {
                Say("puenktchen", "neugierig", "Du, Heike? Wann hast du eigentlich Geburtstag? Ich frage nur so. Aus reiner Neugier. Es hat nichts mit Kuchen zu tun."),
                Say("heike", "froehlich", "Gar nichts mit Kuchen?"),
                Say("puenktchen", "geruehrt", "… Ein bisschen mit Kuchen.")
            }, () => { if (BirthdayUI.Instance != null) BirthdayUI.Instance.Open(); });
            return true;
        }

        private static DialogueLine Say(string who, string mood, string text) { return new DialogueLine { speaker = who, mood = mood, text = text }; }

        private static string Key(string id, int year) { return id + ":" + year; }
        public static bool Done(string id, int year) { return GameManager.Save.days.Contains(Key(id, year)); }

        private static bool Mark(string id, int year)
        {
            SaveData s = GameManager.Save;
            if (Done(id, year)) return false;
            s.days.RemoveAll(x => x.EndsWith(":" + (year - 2)));
            s.days.Add(Key(id, year));
            return true;
        }

        private static void Celebrate(DayData d, int year)
        {
            Effect(d.effect);
            Action give = () =>
            {
                if (!Mark(d.id, year)) return;
                SaveData s = GameManager.Save;
                var parts = new List<string>();
                foreach (ItemStack g in d.gifts) { InventoryManager.Add(g.id, g.count); parts.Add(g.count + "x " + GameDatabase.ItemName(g.id, g.count)); }
                int stars = 2;
                if (d.decoration.Length > 0)
                {
                    if (Hand("deko_" + d.decoration)) parts.Insert(0, GameDatabase.Decoration(d.decoration).name);
                    else stars += 3;
                }
                int taler = 60 + s.level * 25;
                GameManager.Earn(taler, stars);
                GameManager.Count("festtag", 1);
                EventBus.RaiseToast(d.name + ": " + string.Join(", ", parts.ToArray()) + ", " + UIFactory.Number(taler) + " Hof-Taler und " + stars + " Sternentaler für dich!", d.decoration.Length > 0 ? "deco_" + d.decoration : "item_" + d.gifts[0].id);
                AudioManager.Play("level");
                Effect(d.effect);
                EventBus.RaiseFarm();
                GameManager.SaveSoon();
            };
            // Wer die Gäste dieses Tages noch gar nicht kennt, bekommt stattdessen eine hübsche Karte.
            if (GameManager.Save.chapter >= d.chapter) DialogueSystem.Play(d.name, d.lines, give);
            else LetterUI.Show("Liebe Heike!\nHeute ist etwas Besonderes: " + d.name + ".\n" + d.text + "\nWir denken an dich. Dein Tal", give, "Alle aus dem Tal", "puenktchen", d.gifts[0]);
        }

        private static void Party(int year)
        {
            Effect("konfetti");
            DialogueSystem.Play("Alles Gute zum Geburtstag!", GameDatabase.Calendar.birthday, () =>
            {
                if (!Mark(Birthday, year)) return;
                SaveData s = GameManager.Save;
                bool cake = Hand(Cake);
                int taler = 300 + s.level * 40;
                GameManager.Earn(taler, 10);
                InventoryManager.Add("erdbeerkuchen", 3);
                EventBus.RaiseToast("Dein Geburtstag: " + (cake ? "eine Geburtstagstorte für den Hof, " : "") + "3x Erdbeerkuchen, " + UIFactory.Number(taler) + " Hof-Taler und 10 Sternentaler!", "deco_geburtstagstorte");
                AudioManager.Play("level");
                Effect("herzen");
                NewYearSystem.Show(12);
                EventBus.RaiseFarm();
                GameManager.SaveSoon();
            });
        }

        /// <summary>Stellt eine geschenkte Dekoration gleich neben Heike auf; ist kein Platz frei, wartet sie im Lager. Falsch, wenn sie schon da ist.</summary>
        public static bool Hand(string id)
        {
            BuildDef d = BuildCatalog.Get(id);
            if (d == null || FarmGridManager.CountOf(id) + FarmGridManager.StoredCount(id) > 0) return false;
            SaveData s = GameManager.Save;
            s.storage.Add(new ItemStack { id = id, count = 1 });
            Vector2 near = HeikeController.Instance != null ? (Vector2)HeikeController.Instance.transform.position + new Vector2(1f, 0f) : Vector2.zero;
            int x, y;
            if (FarmGridManager.FindSpot(d, s.currentZone, near, out x, out y)) FarmGridManager.Place(d, s.currentZone, x, y, false);
            return true;
        }

        private static void Effect(string id)
        {
            ParticleEffectsManager p = ParticleEffectsManager.Instance;
            if (p == null) return;
            switch (id)
            {
                case "herzen": p.Rain(46, "fx_herz"); break;
                case "konfetti": p.Rain(80, "fx_bluete_rosa", "fx_blatt_gruen", "fx_bluete_weiss", "fx_herz", "fx_funkel", "fx_bluete_rot"); break;
                case "blueten": p.PetalRain(60); break;
                case "laub": p.Rain(60, "fx_blatt"); break;
                case "schnee": p.Rain(80, "fx_flocke", "fx_schnee"); break;
                default: p.Rain(60, "fx_funkel"); break;
            }
        }
    }

    /// <summary>Adventskalender mit vierundzwanzig Türchen. Verpasste Türchen darf man bis nach Weihnachten nachholen.</summary>
    public static class AdventSystem
    {
        public static bool Active { get { DateTime n = GameTime.LocalNow; return n.Month == 12 && n.Day <= 26; } }

        private static SaveData Year()
        {
            SaveData s = GameManager.Save;
            int y = GameTime.LocalNow.Year;
            if (s.adventYear != y) { s.adventYear = y; s.adventDoors.Clear(); }
            return s;
        }

        public static bool IsOpen(int day) { return Year().adventDoors.Contains(day); }
        public static bool CanOpen(int day) { return Active && day <= GameTime.LocalNow.Day && !IsOpen(day); }
        public static bool Waiting { get { return Active && GameDatabase.Calendar.advent.Exists(d => CanOpen(d.day)); } }

        /// <summary>Sind alle Türchen offen? Dann wartet morgen keines mehr.</summary>
        public static bool AllOpen { get { return Year().adventDoors.Count >= GameDatabase.Calendar.advent.Count; } }

        /// <summary>Im Advent steht der Kalender einmal am Tag von selbst bereit.</summary>
        public static bool Tick()
        {
            SaveData s = GameManager.Save;
            if (!Active || s.adventShown == GameTime.Today || !Waiting || AdventUI.Instance == null) return false;
            s.adventShown = GameTime.Today;
            if (Year().adventDoors.Count > 0) { AdventUI.Instance.Open(); return true; }
            DialogueSystem.Play("Der Adventskalender", new List<DialogueLine>
            {
                new DialogueLine { speaker = "puenktchen", mood = "ueberrascht", text = "Heike! Heike! Es ist ADVENT! Und schau, was wir gebastelt haben! Vierundzwanzig Türchen, und hinter jedem steckt etwas!" },
                new DialogueLine { speaker = "heike", mood = "geruehrt", text = "Für mich? Das ist ja das ganze Tal, in klein! Mit der Mühle und dem Bach!" },
                new DialogueLine { speaker = "puenktchen", mood = "stolz", text = "Die Mühle habe ich angemalt. Man erkennt es daran, dass sie Flügelabdrücke hat." }
            }, () => AdventUI.Instance.Open());
            return true;
        }

        public static int Amount(DoorData d) { return d.gift.id == "taler" ? d.gift.count * (150 + GameManager.Save.level * 25) : d.gift.count; }

        public static bool Open(DoorData d)
        {
            if (!CanOpen(d.day)) return false;
            SaveData s = Year();
            s.adventDoors.Add(d.day);
            DailyRewardSystem.Give(d.gift.id, Amount(d));
            if (s.adventDoors.Count == 1 && CalendarSystem.Hand(CalendarSystem.Wreath)) EventBus.RaiseToast("Dazu gibt es einen Adventskranz für deinen Hof!", "deco_adventskranz");
            if (s.adventDoors.Count == GameDatabase.Calendar.advent.Count)
            {
                GameManager.Earn(0, 10);
                EventBus.RaiseToast("Alle vierundzwanzig Türchen sind offen! 10 Sternentaler für dich und frohe Weihnachten!", "icon_fest");
            }
            GameManager.Count("advent", 1);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }
    }

    /// <summary>Post für Heike: erst die geschriebenen Briefe der Reihe nach, danach für immer kleine Grüße aus aller Welt.</summary>
    public static class PostSystem
    {
        private const int First = 900, Between = 129600; // alle anderthalb Tage ein Brief

        public class Letter { public string Sender, Portrait = "", Text; public ItemStack Gift; }

        private static bool Reachable(LetterData l) { return !GameManager.Save.letters.Contains(l.id) && GameManager.Save.chapter >= l.chapter; }

        public static bool Tick()
        {
            SaveData s = GameManager.Save;
            if (s.level < 3 || !s.tutorialDone) return false;
            if (s.nextLetter == 0) { s.nextLetter = GameTime.Now + First; return false; }
            if (GameTime.Now < s.nextLetter) return false;
            LetterData d = GameDatabase.Letters.letters.Find(Reachable);
            int number = s.freeLetters;
            Letter l = d != null ? Fixed(d) : Free(number);
            bool pauline = s.chapter > 29;
            LetterUI.Show(l.Text, () =>
            {
                if (d != null) { if (s.letters.Contains(d.id)) return; s.letters.Add(d.id); }
                else if (s.freeLetters++ != number) return;
                s.nextLetter = GameTime.Now + Between;
                InventoryManager.Add(l.Gift.id, l.Gift.count);
                int taler = 20 + s.level * 10;
                GameManager.Earn(taler);
                GameManager.Count("post", 1);
                LevelSystem.AddEp(5 + s.level * 2);
                EventBus.RaiseToast((pauline ? "Pauline klingelt und winkt" : "Der Postbote Emil winkt dir zu") + ". Im Umschlag: " + l.Gift.count + "x " + GameDatabase.ItemName(l.Gift.id, l.Gift.count) + " und " + UIFactory.Number(taler) + " Hof-Taler", "item_" + l.Gift.id);
                GameManager.SaveSoon();
            }, l.Sender, l.Portrait, l.Gift);
            return true;
        }

        public static Letter Fixed(LetterData d) { return new Letter { Sender = d.sender, Portrait = d.portrait, Text = d.text, Gift = d.gift }; }

        /// <summary>Gruß Nummer n, immer gleich zusammengesetzt, damit man ihn später noch einmal lesen kann.</summary>
        public static Letter Free(int n)
        {
            LetterList l = GameDatabase.Letters;
            List<string> names = GameDatabase.Customers.names;
            string hello = l.hello[n % l.hello.Count];
            string middle = l.middle[(n * 5 + 3) % l.middle.Count];
            if (hello.EndsWith("!")) middle = char.ToUpper(middle[0]) + middle.Substring(1);
            string[] gifts = { "walderdbeere", "honig", "apfel", "gluecksklee", "ei", "himbeere", "schafwolle", "sonnenblume", "feenduenger", "walnuss", "milch" };
            string gift = gifts[n * 3 % gifts.Length];
            string sender = names[(n * 7 + 2) % names.Count];
            return new Letter { Sender = sender, Text = hello + "\n" + middle + "\n" + l.bye[(n * 3 + 1) % l.bye.Count] + "\n" + sender, Gift = new ItemStack { id = gift, count = gift == "feenduenger" || gift == "gluecksklee" ? 1 : 2 + n % 4 } };
        }
    }

    /// <summary>Märchenstunde: Alle paar Tage kennt jemand im Tal eine neue Geschichte.</summary>
    public static class TaleSystem
    {
        private const int Between = 216000; // alle zweieinhalb Tage

        public static bool Read(string id) { return GameManager.Save.tales.Contains(id); }

        private static bool Knows(TaleData t)
        {
            if (t.teller == "heike" || t.teller == "puenktchen" || FriendshipSystem.IsKnown(t.teller)) return true;
            HelperData h = GameDatabase.Helper(t.teller);
            return h != null && HelperSystem.IsUnlocked(h);
        }

        /// <summary>Das neue Märchen, das gerade auf Heike wartet, oder null.</summary>
        public static TaleData Waiting
        {
            get
            {
                SaveData s = GameManager.Save;
                if (s.level < 4 || GameTime.Now < s.nextTale) return null;
                return GameDatabase.Tales.tales.Find(t => !Read(t.id) && Knows(t));
            }
        }

        public static void Finish(TaleData t)
        {
            SaveData s = GameManager.Save;
            if (Read(t.id)) return;
            s.tales.Add(t.id);
            s.nextTale = GameTime.Now + Between;
            GameManager.Earn(0, 2);
            LevelSystem.AddEp(10 + s.level * 4);
            EventBus.RaiseToast("Ein neues Märchen für die Lesestube: „" + t.title + "“. Dazu 2 Sternentaler!", "item_tagebuch");
            GameManager.SaveSoon();
        }
    }
}
