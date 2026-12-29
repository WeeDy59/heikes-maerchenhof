using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Hofhelfer: Sie säen, gießen, ernten, pflücken Obst und versorgen die Tiere. Bezahlt wird im Voraus nach Stunden.
    /// Die Uhr läuft auch bei geschlossener App weiter, genau wie die Arbeit; nur in der Pause bleibt sie stehen.
    /// </summary>
    public static class HelperSystem
    {
        /// <summary>Sekunden je Arbeit, während das Spiel geschlossen ist.</summary>
        public const int OfflineSeconds = 90;
        /// <summary>Mehr als drei Tage im Voraus nimmt niemand an.</summary>
        public const int MaxSeconds = 72 * 3600;
        public static readonly int[] Hours = { 2, 8, 24 };

        public class Job
        {
            public string Skill;
            public PlacedObject Target;
        }

        /// <summary>Was die Helfer in der Zwischenzeit geschafft haben.</summary>
        public class Report
        {
            public int Jobs, Seeds, Ep;
            public readonly List<ItemStack> Items = new List<ItemStack>();
            public readonly List<string> Who = new List<string>();
        }

        public static Report LastReport;

        public static HelperState State(string id) { return GameManager.Save.helpers.Find(h => h.id == id); }
        public static bool IsHired(string id) { return State(id) != null; }
        public static bool IsUnlocked(HelperData h) { return GameManager.Save.level >= h.level; }
        public static bool AnyIdle { get { return GameManager.Save.helpers.Exists(JustDone); } }

        /// <summary>Vor Kurzem Feierabend gemacht: Das wird angezeigt, nach zwölf Stunden aber nicht mehr, damit nichts drängelt.</summary>
        public static bool JustDone(HelperState s) { return !s.paused && s.until <= GameTime.Now && GameTime.Now - s.until < 12 * 3600; }

        /// <summary>Bezahlte Arbeitszeit, die noch übrig ist, in Sekunden.</summary>
        public static int Left(HelperState s) { return s == null ? 0 : s.paused ? s.left : (int)System.Math.Max(0, System.Math.Min(MaxSeconds, s.until - GameTime.Now)); }
        public static string TimeText(HelperState s)
        {
            int m = Mathf.CeilToInt(Left(s) / 60f);
            string min = m % 60 + " Min.";
            return m < 60 ? min : m / 60 + " Std." + (m % 60 > 0 ? " " + min : "");
        }
        public static bool Works(HelperState s) { return !s.paused && s.until > GameTime.Now; }

        /// <summary>Pause machen oder weiterarbeiten. In der Pause bleibt die Uhr stehen.</summary>
        public static void TogglePause(HelperState s)
        {
            int left = Left(s);
            s.paused = !s.paused;
            s.left = left;
            s.until = GameTime.Now + left;
            GameManager.SaveSoon();
        }

        public static string SkillText(HelperData h)
        {
            string t = "";
            foreach (string s in h.skills) t += (t.Length > 0 ? ", " : "") + SkillName(s);
            return t;
        }

        public static string SkillName(string s)
        {
            switch (s)
            {
                case "saeen": return "Säen";
                case "giessen": return "Gießen";
                case "ernten": return "Ernten";
                case "obst": return "Obst pflücken";
                default: return "Tiere füttern und versorgen";
            }
        }

        public static string SkillIcon(string s)
        {
            switch (s)
            {
                case "saeen": return "icon_saat";
                case "giessen": return "icon_wasser";
                case "ernten": return "icon_ernte";
                case "obst": return "item_apfel";
                default: return "icon_futter";
            }
        }

        /// <summary>Lohn für ein paar Stunden Arbeit. Längere Zeiten sind je Stunde günstiger.</summary>
        public static int Wage(HelperData h, int pack)
        {
            float hour = (8f + GameManager.Save.level * 2.2f) * h.wage;
            float n = Hours[pack] * hour * (pack == 0 ? 1f : pack == 1 ? 0.9f : 0.8f);
            int step = n < 300f ? 5 : n < 3000f ? 10 : 50;
            return Mathf.Max(5, Mathf.RoundToInt(n / step) * step);
        }

        public static string WhyNot(HelperData h, int pack)
        {
            if (!IsUnlocked(h)) return "Ab Level " + h.level;
            HelperState s = State(h.id);
            if (s != null && Left(s) + Hours[pack] * 3600 > MaxSeconds) return "Bis dahin ist schon alles bezahlt.";
            int cost = Wage(h, pack);
            return GameManager.CanPay(cost) ? "" : "Es fehlen noch " + (cost - GameManager.Save.taler) + " Hof-Taler.";
        }

        /// <summary>Lohn zahlen. Beim allerersten Mal wird der Helfer damit eingestellt.</summary>
        public static bool Hire(HelperData h, int pack)
        {
            if (WhyNot(h, pack).Length > 0 || !GameManager.Pay(Wage(h, pack))) return false;
            HelperState s = State(h.id);
            if (s == null) { s = new HelperState { id = h.id }; GameManager.Save.helpers.Add(s); }
            s.until = GameTime.Now + Left(s) + Hours[pack] * 3600;
            s.left = 0;
            s.paused = false;
            if (GameManager.Save.helperTick == 0) GameManager.Save.helperTick = GameTime.Now;
            GameManager.SaveSoon();
            return true;
        }

        // ------------------------------------------------------------------ Arbeit finden und erledigen

        /// <summary>Welche Pflanze auf ein leeres Beet kommt: die fest gewählte oder dieselbe wie zuletzt.</summary>
        public static string CropFor(PlacedObject o)
        {
            SaveData s = GameManager.Save;
            foreach (string id in new[] { s.helperCrop, o.lastCrop, s.lastCrop })
            {
                CropData c = string.IsNullOrEmpty(id) ? null : GameDatabase.Crop(id);
                if (c == null || c.storyOnly || !CropSystem.IsUnlocked(c)) continue;
                return GameManager.CanPay(c.seedCost * CropSystem.SeedsNeeded(o)) ? id : id == "walderdbeere" ? id : null;
            }
            return "walderdbeere";
        }

        private static bool Fits(PlacedObject o, string skill)
        {
            switch (skill)
            {
                case "saeen": return CropSystem.IsEmpty(o) && CropFor(o) != null;
                case "giessen": return CropSystem.IsGrowing(o) && !o.watered && o.ready - GameTime.Now > 20;
                case "ernten": return CropSystem.IsRipe(o) && !GameDatabase.Crop(o.crop).storyOnly;
                case "obst": return ForageSystem.IsFind(o) || o.id.StartsWith("baum_") && TreeSystem.IsRipe(o);
                default:
                    if (!o.id.StartsWith("stall_")) return false;
                    return AnimalStable.IsReady(o) || AnimalStable.IsHungry(o) && InventoryManager.Count(AnimalStable.Kind(o).feed) >= AnimalStable.FeedNeeded(o);
            }
        }

        /// <summary>Nächste sinnvolle Arbeit. Gebiet 0 heißt: überall.</summary>
        public static Job Find(HelperData h, int zone, HashSet<int> taken, Vector2? near)
        {
            Job best = null;
            float bestScore = float.MaxValue;
            // Erst ernten, dann säen, zuletzt gießen: so steht kein Beet lange leer.
            for (int k = h.skills.Count - 1; k >= 0; k--)
            {
                string skill = h.skills[k];
                float rank = skill == "ernten" ? 0f : skill == "saeen" ? 40f : skill == "giessen" ? 80f : 0f;
                foreach (PlacedObject o in GameManager.Save.objects)
                {
                    if (zone > 0 && o.zone != zone || taken != null && taken.Contains(o.uid) || !Fits(o, skill)) continue;
                    if (near == null) { if (rank < bestScore) { bestScore = rank; best = new Job { Skill = skill, Target = o }; } break; }
                    float score = rank + ((Vector2)FarmGridManager.WorldOf(o) - near.Value).magnitude;
                    if (score >= bestScore) continue;
                    bestScore = score;
                    best = new Job { Skill = skill, Target = o };
                }
            }
            return best;
        }

        public static bool StillFits(Job j) { return GameManager.Save.objects.Contains(j.Target) && Fits(j.Target, j.Skill); }

        /// <summary>Erledigt die Arbeit nach denselben Regeln wie bei Heike.</summary>
        public static bool Do(HelperState s, Job j)
        {
            if (!Works(s) || !StillFits(j)) return false;
            PlacedObject o = j.Target;
            bool ok;
            LevelSystem.Share = 0.5f;
            try
            {
                switch (j.Skill)
                {
                    case "saeen": ok = CropSystem.Sow(o, CropFor(o)); break;
                    case "giessen": ok = CropSystem.Water(o, true); break;
                    case "ernten": ok = CropSystem.Harvest(o); break;
                    case "obst": ok = ForageSystem.IsFind(o) ? ForageSystem.Pick(o) : TreeSystem.Harvest(o); break;
                    default: ok = AnimalStable.IsReady(o) ? AnimalStable.Collect(o) : AnimalStable.Feed(o); break;
                }
            }
            finally { LevelSystem.Share = 1f; }
            if (!ok) return false;
            s.done++;
            GameManager.Count("helper", 1);
            EventBus.RaiseProgress("helper", s.id, 1);
            return true;
        }

        // ------------------------------------------------------------------ Arbeit bei geschlossener App

        /// <summary>Holt nach, was seit dem letzten Mal geschafft wurde. Gibt null zurück, wenn es nichts zu erzählen gibt.</summary>
        public static Report CatchUp()
        {
            SaveData s = GameManager.Save;
            long now = GameTime.Now;
            long from = s.helperTick;
            s.helperTick = now;
            if (from <= 0 || now - from < OfflineSeconds || !s.helpers.Exists(h => h.until > from && !h.paused)) return null;
            var before = new Dictionary<string, int>();
            foreach (ItemStack i in s.inventory) before[i.id] = i.count;
            int taler = s.taler;
            var report = new Report();
            var crew = new List<HelperState>();
            var next = new List<long>();
            foreach (HelperState h in s.helpers)
                if (h.until > from && !h.paused) { crew.Add(h); next.Add(from + OfflineSeconds + crew.Count * 7); }
            EventBus.Quiet = LevelSystem.Saving = true;
            LevelSystem.Saved = 0;
            try
            {
                for (int guard = 0; guard < 40000; guard++)
                {
                    int k = 0;
                    for (int i = 1; i < crew.Count; i++) if (next[i] < next[k]) k = i;
                    if (next[k] > now) break;
                    GameTime.Frozen = next[k];
                    HelperState h = crew[k];
                    if (!Works(h)) { next[k] = long.MaxValue; continue; } // Feierabend
                    Job j = Find(GameDatabase.Helper(h.id), 0, null, null);
                    if (j != null && Do(h, j))
                    {
                        report.Jobs++;
                        if (!report.Who.Contains(h.id)) report.Who.Add(h.id);
                        next[k] += OfflineSeconds;
                    }
                    else next[k] = Pause(crew, next, k);
                }
            }
            finally
            {
                GameTime.Frozen = 0;
                EventBus.Quiet = LevelSystem.Saving = false;
            }
            if (report.Jobs == 0) return null;
            foreach (ItemStack i in s.inventory)
            {
                int old;
                before.TryGetValue(i.id, out old);
                if (i.count > old) report.Items.Add(new ItemStack { id = i.id, count = i.count - old });
            }
            report.Items.Sort((a, b) => (b.count * GameDatabase.Item(b.id).price).CompareTo(a.count * GameDatabase.Item(a.id).price));
            report.Seeds = Mathf.Max(0, taler - s.taler);
            report.Ep = LevelSystem.Saved;
            LevelSystem.Saved = 0;
            LevelSystem.AddEp(report.Ep);
            EventBus.RaiseWallet();
            EventBus.RaiseInventory();
            EventBus.RaiseQuests();
            EventBus.RaiseFarm();
            foreach (PlacedObject o in s.objects) if (o.zone == s.currentZone) EventBus.RaiseObject(o);
            GameManager.SaveSoon();
            LastReport = report;
            return report;
        }

        /// <summary>Gerade nichts zu tun: warten, bis etwas reif wird oder ein anderer Helfer fertig ist.</summary>
        private static long Pause(List<HelperState> crew, List<long> next, int k)
        {
            long t = next[k];
            long wake = long.MaxValue;
            foreach (PlacedObject o in GameManager.Save.objects) if (o.ready > t && o.ready < wake) wake = o.ready;
            for (int i = 0; i < crew.Count; i++) if (i != k && next[i] >= t && next[i] < wake) wake = next[i];
            return wake == long.MaxValue ? wake : System.Math.Max(t + 15, wake + 1);
        }
    }
}
