using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Fundstellen: In jedem offenen Gebiet wachsen Beeren, Pilze, Kräuter und andere Schätze immer wieder nach.</summary>
    public static class ForageSystem
    {
        public const string Id = "obst_fund";
        public const int Between = 5400, PerZone = 3, MinLevel = 3;

        public static bool IsFind(PlacedObject o) { return o.id == Id; }

        public static void Tick()
        {
            SaveData s = GameManager.Save;
            if (s.level < MinLevel) return;
            long now = GameTime.Now;
            if (s.nextFind == 0) s.nextFind = now;
            if (now < s.nextFind) return;
            int fresh = (int)System.Math.Min(PerZone, 1 + (now - s.nextFind) / Between);
            s.nextFind = now + Between;
            bool any = false;
            foreach (ZoneState z in s.zones)
            {
                if (!z.open) continue;
                int have = s.objects.FindAll(o => o.zone == z.id && IsFind(o)).Count;
                for (int i = Mathf.Min(fresh, PerZone - have); i > 0; i--) any |= Grow(z.id);
            }
            if (!any) return;
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
        }

        /// <summary>Lässt auf einem freien Feld eine Fundstelle wachsen.</summary>
        public static bool Grow(int zone)
        {
            List<string> finds = GameDatabase.Zone(zone).finds;
            if (finds.Count == 0) return false;
            for (int t = 0; t < 80; t++)
            {
                int x = Random.Range(IsoGrid.Min, IsoGrid.Max + 1);
                int y = Random.Range(IsoGrid.Min, IsoGrid.Max + 1);
                if (!FarmGridManager.CellFree(zone, x, y)) continue;
                SaveData s = GameManager.Save;
                s.objects.Add(new PlacedObject { uid = s.nextUid++, id = Id, zone = zone, gx = x, gy = y, crop = Choose(finds) });
                return true;
            }
            return false;
        }

        /// <summary>Was die Geschichte gerade braucht, wächst öfter nach.</summary>
        private static string Choose(List<string> finds)
        {
            string wanted = finds.Find(Wanted);
            return wanted != null && Random.value < 0.6f ? wanted : finds[Random.Range(0, finds.Count)];
        }

        /// <summary>Soll Heike dieses Ding gerade für die Geschichte sammeln?</summary>
        private static bool Wanted(string item)
        {
            QuestData q = QuestManager.Main;
            return q != null && q.goals.Exists(g => g.type == "collect" && g.target == item);
        }

        /// <summary>Wie viel eine Fundstelle hergibt: von Günstigem mehr, von Kostbarem weniger, im Pilzwald doppelt. Was die Geschichte braucht, gibt es reichlicher.</summary>
        public static int Amount(int zone, string item)
        {
            int price = Mathf.Max(1, GameDatabase.Item(item).price);
            int n = Mathf.Clamp(Mathf.RoundToInt(70f / price), 1, 5) * (zone == 8 ? 2 : 1);
            return Wanted(item) ? Mathf.Max(3, n) : n;
        }

        public static bool Pick(PlacedObject o)
        {
            if (!IsFind(o) || !GameManager.Save.objects.Remove(o)) return false;
            string item = GameDatabase.Item(o.crop) != null ? o.crop : "klee";
            int n = Amount(o.zone, item);
            Vector3 at = FarmGridManager.WorldOf(o);
            InventoryManager.Add(item, n);
            EventBus.RaiseGained(item, n, at);
            LevelSystem.AddEp(4 + GameManager.Save.level / 2, at);
            GameManager.Count("forage", 1);
            EventBus.RaiseProgress("collect", item, n);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        /// <summary>Beim Freilegen steckt im Gestrüpp gleich ein ganzer Korb voll.</summary>
        public static void Basket(int zone, int worth, Vector3 at)
        {
            var finds = new List<string>(GameDatabase.Zone(zone).finds);
            for (int i = 0; i < 3 && finds.Count > 0; i++)
            {
                string item = finds[Random.Range(0, finds.Count)];
                finds.Remove(item);
                int n = Mathf.Clamp(Mathf.RoundToInt(worth * 0.1f / GameDatabase.Item(item).price), 3, 15);
                InventoryManager.Add(item, n);
                EventBus.RaiseGained(item, n, at + new Vector3((i - 1) * 1.3f, 0.3f, 0f));
            }
        }
    }
}
