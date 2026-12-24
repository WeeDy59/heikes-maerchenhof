using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Erfahrung und Level 1–100, danach geht es im Endlosmodus einfach weiter.</summary>
    public static class LevelSystem
    {
        public static int Needed(int level)
        {
            List<LevelData> l = GameDatabase.Levels.levels;
            if (level <= l.Count) return Mathf.Max(1, l[level - 1].ep);
            return l[l.Count - 1].ep + (level - l.Count) * 500;
        }

        public static LevelData Info(int level)
        {
            List<LevelData> l = GameDatabase.Levels.levels;
            return l[Mathf.Clamp(level, 1, l.Count) - 1];
        }

        public static string Title
        {
            get
            {
                SaveData s = GameManager.Save;
                if (s.chapter > 20) return "Hüterin des Sternensees";
                if (s.chapter > 10) return "Meisterin des Erdbeertals";
                return Info(s.level).title;
            }
        }

        public static void AddEp(int amount) { AddEp(amount, null); }

        public static void AddEp(int amount, Vector3? at)
        {
            if (amount <= 0) return;
            SaveData s = GameManager.Save;
            PlacedObject house = s.objects.Find(o => o.id == "haus");
            if (house != null && house.level > 1)
            {
                float bonus = amount * (house.level == 2 ? 0.05f : 0.10f);
                amount += Mathf.FloorToInt(bonus) + (Random.value < bonus - Mathf.Floor(bonus) ? 1 : 0);
            }
            s.ep += amount;
            if (at.HasValue) EventBus.RaiseGained("ep", amount, at.Value + new Vector3(0f, 0.45f, 0f));
            while (s.ep >= Needed(s.level))
            {
                s.ep -= Needed(s.level);
                s.level++;
                LevelData d = Info(s.level);
                GameManager.Earn(d.taler, d.stars);
                EventBus.RaiseLevelUp(s.level);
                EventBus.RaiseProgress("level", "", 1);
                GameManager.SaveSoon();
            }
            EventBus.RaiseWallet();
        }

        /// <summary>Alles, was mit diesem Level neu dazukommt: Bildschlüssel und Name.</summary>
        public static List<KeyValuePair<string, string>> Unlocks(int level)
        {
            var r = new List<KeyValuePair<string, string>>();
            foreach (ZoneData z in GameDatabase.Zones.zones) if (z.level == level && level > 1) r.Add(new KeyValuePair<string, string>("icon_karte", z.name));
            foreach (CropData c in GameDatabase.Crops.crops) if (c.level == level && !c.storyOnly) r.Add(new KeyValuePair<string, string>("item_" + c.id, c.name));
            foreach (BuildDef d in BuildCatalog.All)
                if (d.Level == level && d.Buyable && d.Kind != BuildKind.Obstacle && d.Season.Length == 0) r.Add(new KeyValuePair<string, string>(BuildCatalog.SpriteKey(d), d.Name));
            foreach (RecipeData c in GameDatabase.Workshops.recipes) if (c.level == level) r.Add(new KeyValuePair<string, string>("item_" + c.id, c.name));
            return r;
        }
    }
}
