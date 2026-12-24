using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    /// <summary>Stellt die fünf Regale des Hofladens zusammen (plus das eigene Lager).</summary>
    public static class ShopManager
    {
        public static readonly string[] Tabs = { "Felder", "Bäume", "Ställe", "Gebäude", "Schmuck", "Lager" };

        public static List<BuildDef> Items(int tab)
        {
            var list = new List<BuildDef>();
            foreach (BuildDef d in BuildCatalog.All)
            {
                if (tab == 5)
                {
                    if (FarmGridManager.StoredCount(d.Id) > 0) list.Add(d);
                    continue;
                }
                if (!d.Buyable || d.Kind == BuildKind.Obstacle) continue;
                bool fits = tab == 0 ? d.Kind == BuildKind.Plot
                    : tab == 1 ? d.Kind == BuildKind.Tree
                    : tab == 2 ? d.Kind == BuildKind.Stable
                    : tab == 3 ? d.Kind == BuildKind.Workshop || d.Kind == BuildKind.Building
                    : d.Kind == BuildKind.Decoration && (d.Season.Length == 0 || SeasonEventSystem.CurrentId == d.Season);
                if (fits) list.Add(d);
            }
            list.Sort((a, b) => a.Season != b.Season ? (a.Season.Length == 0 ? 1 : -1) : a.Level != b.Level ? a.Level.CompareTo(b.Level) : a.Cost.CompareTo(b.Cost));
            return list;
        }

        /// <summary>Kleine Zaubereien gegen Sternentaler – nur mit erspielten, nie mit echtem Geld.</summary>
        public static bool BuyMagic(string item, int amount, int stars)
        {
            if (!GameManager.Pay(0, stars)) { EventBus.RaiseToast("Dafür fehlen noch Sternentaler. Es gibt sie bei jedem neuen Level!", "icon_stern"); return false; }
            InventoryManager.Add(item, amount);
            EventBus.RaiseToast(amount + "x " + GameDatabase.ItemName(item, amount) + " liegt jetzt in der Scheune.", "item_" + item);
            GameManager.SaveSoon();
            return true;
        }
    }
}
