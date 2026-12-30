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

        /// <summary>Maßstab für Belohnungen. Er wächst langsamer als der Bedarf, damit es auch nach Monaten noch Neues freizuschalten gibt.</summary>
        public static int Worth(int level)
        {
            List<LevelData> l = GameDatabase.Levels.levels;
            if (level <= l.Count) return Mathf.Max(1, l[level - 1].worth);
            return l[l.Count - 1].worth + (level - l.Count) * 100;
        }

        /// <summary>Wartet die Geschichte schon auf das nächste Level? Dann zählt alles dreifach, damit niemand lange festhängt.</summary>
        public static bool StoryWaits
        {
            get
            {
                SaveData s = GameManager.Save;
                ChapterData c = QuestManager.Chapter;
                if (c == null) return false;
                if (s.questIndex < 0) return s.level < c.level;
                QuestData q = QuestManager.Main;
                return q != null && q.goals.Exists(g => g.type == "level" && g.amount > s.level);
            }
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
                if (s.chapter > 48) return "Heike vom Märchenhof";
                if (s.chapter > 38) return "Das Herz des Tals";
                if (s.chapter > 28) return "Die gute Seele des Tals";
                if (s.chapter > 20) return "Hüterin des Sternensees";
                if (s.chapter > 10) return "Meisterin des Erdbeertals";
                return Info(s.level).title;
            }
        }

        /// <summary>Anteil der Erfahrung: Was Helfer erledigen, bringt halb so viel wie eigene Arbeit.</summary>
        public static float Share = 1f;
        /// <summary>Ist die Sparbüchse offen, wird Erfahrung nur gesammelt und später auf einmal gutgeschrieben.</summary>
        public static bool Saving;
        public static int Saved;

        public static void AddEp(int amount) { AddEp(amount, null); }

        public static void AddEp(int amount, Vector3? at)
        {
            if (amount <= 0) return;
            if (Share < 1f) amount = Mathf.Max(1, Mathf.RoundToInt(amount * Share));
            if (Saving) { Saved += amount; return; }
            SaveData s = GameManager.Save;
            if (StoryWaits) amount *= 3;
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
            foreach (HelperData h in GameDatabase.Helpers.helpers) if (h.level == level) r.Add(new KeyValuePair<string, string>("portrait_" + h.id + "_froehlich", h.name + " hilft dir gern"));
            foreach (FishData f in GameDatabase.Fish.fish) if (f.level == level && f.id != "theodor") r.Add(new KeyValuePair<string, string>("item_" + f.id, f.name));
            foreach (RecipeData c in GameDatabase.Workshops.recipes) if (c.level == level) r.Add(new KeyValuePair<string, string>("item_" + c.id, c.name));
            return r;
        }
    }
}
