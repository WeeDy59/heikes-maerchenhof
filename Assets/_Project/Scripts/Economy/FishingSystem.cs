using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Angeln am Bach, am Spiegelsee und am Meer: wer wann beißt, wie groß er ist und was die Flaschenpost erzählt.</summary>
    public static class FishingSystem
    {
        public const string Bait = "fischbrot";
        public const int MinLevel = 4, BaitPack = 10;

        public class Catch
        {
            public FishData Fish;
            public int Size, Taler, Stars, Ep;
            public bool New, Record;
            public string Letter = "";
        }

        public static bool Unlocked { get { return GameManager.Save.level >= MinLevel; } }
        public static bool Known(string id) { return State(id) != null; }
        public static FishState State(string id) { return GameManager.Save.fish.Find(f => f.id == id); }
        public static int BaitCount { get { return InventoryManager.Count(Bait); } }
        public static int BaitCost { get { return 40 + GameManager.Save.level * 3; } }
        public static bool Night { get { return TimeManager.Instance != null && (TimeManager.Instance.Phase == DayPhase.Nacht || TimeManager.Instance.Phase == DayPhase.Abend); } }

        /// <summary>Angelplatz eines Gebiets: bach, see, meer oder leer.</summary>
        public static string SpotOf(int zone)
        {
            if (zone == 1 || zone == 8 || zone == 10) return "bach";
            if (zone == 4) return GameManager.Save.repairs.Contains("quelle") ? "bach" : "";
            return zone == 5 ? "see" : zone == 11 ? "meer" : "";
        }

        /// <summary>Liegt die angetippte Stelle im Wasser?</summary>
        public static bool IsWater(Vector2 w)
        {
            int zone = GameManager.Save.currentZone;
            if (Mathf.Abs(w.x) > 13f) return false;
            if (zone == 11) return w.y > 5.8f && w.y < 10.3f;
            return zone == 5 ? w.y > 5.2f && w.y < 7.9f : (zone == 1 || zone == 4 || zone == 8 || zone == 10) && w.y > 5.2f && w.y < 6.6f;
        }

        public static bool BuyBait()
        {
            if (!GameManager.Pay(BaitCost)) return false;
            InventoryManager.Add(Bait, BaitPack);
            GameManager.SaveSoon();
            return true;
        }

        /// <summary>Beim ersten Mal liegt eine Schale Fischbrot bereit.</summary>
        public static bool Welcome()
        {
            SaveData s = GameManager.Save;
            if (s.fishingKnown) return false;
            s.fishingKnown = true;
            InventoryManager.Add(Bait, 12);
            GameManager.SaveSoon();
            return true;
        }

        public static bool Bites(FishData f, string spot)
        {
            return f.spot == spot && f.level <= GameManager.Save.level && (f.time.Length == 0 || f.time == "nacht" == Night);
        }

        /// <summary>Wer beißt? Unbekannte Fische sind neugieriger, damit das Fischbuch schön wächst.</summary>
        public static FishData Pick(string spot)
        {
            float sum = 0f;
            foreach (FishData f in GameDatabase.Fish.fish) if (Bites(f, spot)) sum += Weight(f);
            float r = Random.value * sum;
            FishData last = null;
            foreach (FishData f in GameDatabase.Fish.fish)
            {
                if (!Bites(f, spot)) continue;
                last = f;
                r -= Weight(f);
                if (r <= 0f) break;
            }
            return last;
        }

        private static float Weight(FishData f) { return f.weight * (Known(f.id) ? 1f : 1.8f); }

        /// <summary>Der Fisch ist an Land. Das Fischbrot ist nur dann verbraucht, wenn wirklich etwas angebissen hat.</summary>
        public static Catch Land(FishData f)
        {
            SaveData s = GameManager.Save;
            InventoryManager.Remove(Bait, 1);
            float t = Mathf.Pow(Random.value, 1.7f);
            var c = new Catch { Fish = f, Size = Mathf.RoundToInt(Mathf.Lerp(f.min, f.max, t)) };
            FishState st = State(f.id);
            c.New = st == null;
            if (st == null) { st = new FishState { id = f.id }; s.fish.Add(st); }
            c.Record = !c.New && c.Size > st.best;
            st.count++;
            st.best = Mathf.Max(st.best, c.Size);
            ItemData item = GameDatabase.Item(f.id);
            if (item != null) InventoryManager.Add(f.id, 1);
            else c.Stars = c.New ? 5 : 1; // Theodor schwimmt immer wieder nach Hause
            c.Ep = 3 + Mathf.RoundToInt(Mathf.Sqrt(item != null ? item.price : 400) * (c.New ? 3f : 1f));
            if (c.New) c.Taler = 20 + f.level * 8;
            if (s.fishLetters < GameDatabase.Fish.letters.Count && s.level >= MinLevel && Random.value < (s.fishLetters == 0 ? 0.2f : 0.07f))
            {
                c.Letter = GameDatabase.Fish.letters[s.fishLetters];
                s.fishLetters++;
                c.Taler += 25 + s.level * 5;
                if (s.fishLetters % 4 == 0) c.Stars++;
            }
            GameManager.Earn(c.Taler, c.Stars);
            GameManager.Count("fish", 1);
            EventBus.RaiseProgress("fish", f.id, 1);
            LevelSystem.AddEp(c.Ep);
            GameManager.SaveSoon();
            return c;
        }
    }
}
