using System;
using System.Collections.Generic;
using UnityEngine;
using Random = UnityEngine.Random;

namespace HeikesMaerchenhof
{
    /// <summary>Glücksschweinchen: Alle paar Stunden steckt ein Gratis-Geschenk darin. Zum Neujahrsfest sogar doppelt so oft.</summary>
    public static class LuckSystem
    {
        public const string Id = "deko_gluecksschwein";
        public static int Between { get { return SeasonEventSystem.NewYear ? 5400 : 10800; } }
        public static bool Ready { get { return GameTime.Now >= GameManager.Save.nextLuck; } }
        public static long Wait { get { return Math.Max(0, GameManager.Save.nextLuck - GameTime.Now); } }

        /// <summary>Was diesmal darin steckt: Taler, Schätze der Wildnis, kleine Zaubereien oder ein Sternentaler.</summary>
        private static ItemStack Draw()
        {
            SaveData s = GameManager.Save;
            float r = Random.value;
            if (r < 0.28f) return new ItemStack { id = "taler", count = 40 + s.level * 20 };
            if (r < 0.40f) return new ItemStack { id = "gluecksklee", count = 2 };
            if (r < 0.54f) return new ItemStack { id = "feenduenger", count = 2 };
            if (r < 0.63f) return new ItemStack { id = "zaubergiesskanne", count = 1 };
            if (r < 0.71f) return new ItemStack { id = "stars", count = 1 };
            List<ZoneState> open = s.zones.FindAll(z => z.open);
            List<string> finds = GameDatabase.Zone(open[Random.Range(0, open.Count)].id).finds;
            string item = finds[Random.Range(0, finds.Count)];
            return new ItemStack { id = item, count = Mathf.Clamp(140 / Mathf.Max(1, GameDatabase.Item(item).price), 2, 10) };
        }

        public static bool Take(Vector3 at)
        {
            if (!Ready) return false;
            SaveData s = GameManager.Save;
            ItemStack g = Draw();
            s.nextLuck = GameTime.Now + Between;
            string text = UIFactory.Number(g.count) + " ";
            if (g.id == "taler") { GameManager.Earn(g.count); text += "Hof-Taler"; EventBus.RaiseGained("taler", g.count, at); }
            else if (g.id == "stars") { GameManager.Earn(0, g.count); text += "Sternentaler"; }
            else { InventoryManager.Add(g.id, g.count); text += GameDatabase.ItemName(g.id, g.count); EventBus.RaiseGained(g.id, g.count, at); }
            GameManager.Count("luck", 1);
            EventBus.RaiseToast("Glück gehabt! Im Schweinchen steckte ein Geschenk: " + text, "deco_gluecksschwein");
            EventBus.RaiseWallet();
            GameManager.SaveSoon();
            return true;
        }
    }

    /// <summary>Neujahrsfest: einmal im Jahr ein Geschenk von Pünktchen, dazu Feuerwerk über dem Hof.</summary>
    public static class NewYearSystem
    {
        private static float next = 6f;

        /// <summary>Das Neujahrsgeschenk, sobald gerade nichts anderes ansteht.</summary>
        public static bool Tick()
        {
            if (!SeasonEventSystem.NewYear || !GameManager.Save.tutorialDone) return false;
            EventState st = SeasonEventSystem.State;
            DateTime now = GameTime.LocalNow;
            if (!st.midnight && now.Month == 1 && now.Day == 1 && now.Hour == 0)
            {
                st.midnight = true;
                EventBus.RaiseToast("Es ist Mitternacht. Ein frohes neues Jahr " + now.Year + "!", "icon_fest");
                Show(14);
                GameManager.SaveSoon();
                return true;
            }
            if (st.gift) return false;
            SeasonEventData e = SeasonEventSystem.Current;
            bool again = FarmGridManager.CountOf(LuckSystem.Id) + FarmGridManager.StoredCount(LuckSystem.Id) > 0;
            Show(5);
            DialogueSystem.Play(e.name, again ? e.again : e.hello, () => Give(st, again));
            return true;
        }

        private static void Give(EventState st, bool again)
        {
            if (st.gift) return;
            st.gift = true;
            SaveData s = GameManager.Save;
            int taler = 100 + s.level * 30;
            GameManager.Earn(taler, 3);
            if (again) InventoryManager.Add("gluecksklee", 13);
            else
            {
                // Das Schweinchen sucht sich gleich einen Platz neben Heike; ist keiner frei, wartet es im Lager.
                s.storage.Add(new ItemStack { id = LuckSystem.Id, count = 1 });
                BuildDef d = BuildCatalog.Get(LuckSystem.Id);
                Vector2 near = HeikeController.Instance != null ? (Vector2)HeikeController.Instance.transform.position + new Vector2(1f, 0f) : Vector2.zero;
                int x, y;
                if (FarmGridManager.FindSpot(d, s.currentZone, near, out x, out y)) FarmGridManager.Place(d, s.currentZone, x, y, false);
                s.nextLuck = 0;
            }
            EventBus.RaiseToast("Dein Neujahrsgeschenk: " + (again ? "13x Glücksklee" : "ein Glücksschweinchen") + ", " + UIFactory.Number(taler) + " Hof-Taler und 3 Sternentaler!", again ? "item_gluecksklee" : "deco_gluecksschwein");
            AudioManager.Play("level");
            Show(8);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
        }

        public static void Show(int rockets, bool dark = true) { if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.FireworkShow(rockets, dark); }

        /// <summary>Zwischendurch steigen einzelne Raketen auf: am Abend öfter, in der Silvesternacht ohne Pause.</summary>
        public static void Ambient(float dt)
        {
            next -= dt;
            if (next > 0f) return;
            DateTime n = GameTime.LocalNow;
            bool party = n.Month == 12 && n.Day == 31 && n.Hour == 23 && n.Minute >= 55 || n.Month == 1 && n.Day == 1 && n.Hour == 0 && n.Minute < 30;
            bool dark = TimeManager.Instance != null && (TimeManager.Instance.Phase == DayPhase.Abend || TimeManager.Instance.Phase == DayPhase.Nacht);
            next = party ? Random.Range(0.8f, 2f) : dark ? Random.Range(5f, 10f) : Random.Range(25f, 45f);
            if (!UIWindow.AnyOpen && !DialogueSystem.Busy) Show(dark && !party ? Random.Range(1, 4) : 1, party);
        }
    }
}
