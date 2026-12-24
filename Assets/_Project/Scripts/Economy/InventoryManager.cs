using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    /// <summary>Die Scheune: unbegrenzter Platz für alles, was der Hof hergibt.</summary>
    public static class InventoryManager
    {
        public static int Count(string id)
        {
            ItemStack s = GameManager.Save.inventory.Find(x => x.id == id);
            return s == null ? 0 : s.count;
        }

        public static void Add(string id, int amount)
        {
            if (amount <= 0) return;
            ItemStack s = GameManager.Save.inventory.Find(x => x.id == id);
            if (s == null) { s = new ItemStack { id = id }; GameManager.Save.inventory.Add(s); }
            s.count += amount;
            EventBus.RaiseInventory();
        }

        public static bool Remove(string id, int amount)
        {
            ItemStack s = GameManager.Save.inventory.Find(x => x.id == id);
            if (s == null || s.count < amount) return false;
            s.count -= amount;
            if (s.count <= 0) GameManager.Save.inventory.Remove(s);
            EventBus.RaiseInventory();
            return true;
        }

        /// <summary>Kategorie "alles" zeigt alles. Sortierung: name, menge oder wert.</summary>
        public static List<ItemStack> List(string category, string search, string sort)
        {
            var list = new List<ItemStack>();
            string q = (search ?? "").Trim().ToLowerInvariant();
            foreach (ItemStack s in GameManager.Save.inventory)
            {
                ItemData d = GameDatabase.Item(s.id);
                if (d == null || s.count <= 0) continue;
                if (category != "alles" && d.category != category) continue;
                if (q.Length > 0 && !d.name.ToLowerInvariant().Contains(q) && !d.plural.ToLowerInvariant().Contains(q)) continue;
                list.Add(s);
            }
            list.Sort((a, b) =>
            {
                ItemData x = GameDatabase.Item(a.id), y = GameDatabase.Item(b.id);
                int c = sort == "menge" ? b.count.CompareTo(a.count) : sort == "wert" ? y.price.CompareTo(x.price) : 0;
                return c != 0 ? c : string.Compare(x.name, y.name, System.StringComparison.CurrentCultureIgnoreCase);
            });
            return list;
        }
    }
}
