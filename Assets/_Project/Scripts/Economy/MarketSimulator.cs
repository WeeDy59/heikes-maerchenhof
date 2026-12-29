using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Marktpreise ohne Internet: Sie ändern sich jeden Tag ein wenig, und drei Waren sind besonders gefragt.</summary>
    public static class MarketSimulator
    {
        private static string cachedDay = "";
        private static int cachedLevel;
        private static readonly List<string> wanted = new List<string>();

        private static int DaySeed(string salt) { return StorybookSpriteGenerator.StableHash(GameTime.Today + salt); }

        public static List<string> Wanted
        {
            get
            {
                int level = GameManager.Save.level;
                if (cachedDay == GameTime.Today && cachedLevel == level) return wanted;
                cachedDay = GameTime.Today;
                cachedLevel = level;
                wanted.Clear();
                var pool = GameDatabase.Items.items.FindAll(i => i.level <= level && i.category != "besonderes" && i.category != "futter" && i.id != "goldene_erdbeere" && (i.category != "fisch" || FishingSystem.Known(i.id)));
                for (int k = 0; k < 40 && wanted.Count < 3 && pool.Count > 0; k++)
                {
                    string id = pool[DaySeed("markt" + k) % pool.Count].id;
                    if (!wanted.Contains(id)) wanted.Add(id);
                }
                return wanted;
            }
        }

        public static bool IsWanted(string id) { return Wanted.Contains(id); }

        /// <summary>−1 = heute günstiger, 0 = normal, 1 = heute teurer.</summary>
        public static int Trend(string id)
        {
            if (IsWanted(id)) return 1;
            int v = DaySeed(id) % 31 - 15;
            return v < -5 ? -1 : v > 5 ? 1 : 0;
        }

        public static int Price(string id)
        {
            ItemData d = GameDatabase.Item(id);
            if (d == null) return 0;
            float p = d.price * (1f + (DaySeed(id) % 31 - 15) / 100f);
            if (IsWanted(id)) p = d.price * 1.6f;
            if (GameManager.Save.objects.Exists(o => o.id == "markt")) p *= 1.1f;
            return Math.Max(1, Mathf.RoundToInt(p));
        }

        public static bool Sell(string id, int amount)
        {
            if (id == "goldene_erdbeere" || !InventoryManager.Remove(id, amount)) return false;
            GameManager.Earn(Price(id) * amount);
            GameManager.Count("sell", amount);
            EventBus.RaiseProgress("sell", id, amount);
            GameManager.SaveSoon();
            return true;
        }
    }
}
