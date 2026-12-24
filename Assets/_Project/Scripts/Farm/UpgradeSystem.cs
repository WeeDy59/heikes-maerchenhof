namespace HeikesMaerchenhof
{
    /// <summary>Ausbauten für Haus (3 Stufen), Ställe und Werkstuben (je 3 Stufen).</summary>
    public static class UpgradeSystem
    {
        public class Offer { public string Name, Text, Blocked = ""; public int Cost, Level; }

        /// <summary>Nächster möglicher Ausbau oder null.</summary>
        public static Offer Next(PlacedObject o)
        {
            if (o.level >= 3) return null;
            Offer f;
            if (o.id == "haus")
            {
                UpgradeData u = GameDatabase.Buildings.upgrades.Find(x => x.target == "haus" && x.stage == o.level + 1);
                if (u == null) return null;
                f = new Offer { Name = u.name, Text = u.text, Cost = u.cost, Level = u.level };
            }
            else if (o.id.StartsWith("stall_"))
                f = new Offer { Name = "Größerer Stall", Text = "Ein Tier mehr und ein Produkt mehr je Runde.", Cost = AnimalStable.UpgradeCost(o), Level = AnimalStable.UpgradeLevel(o) };
            else if (GameDatabase.Workshop(o.id) != null)
                f = new Offer { Name = "Bessere Einrichtung", Text = "20 % schneller und ein Platz mehr in der Warteschlange.", Cost = WorkshopSystem.UpgradeCost(o), Level = WorkshopSystem.UpgradeLevel(o) };
            else return null;
            if (GameManager.Save.level < f.Level) f.Blocked = "Ab Level " + f.Level;
            else if (!GameManager.CanPay(f.Cost)) f.Blocked = "Es fehlen noch " + (f.Cost - GameManager.Save.taler) + " Hof-Taler.";
            return f;
        }

        public static bool Buy(PlacedObject o)
        {
            Offer f = Next(o);
            if (f == null || f.Blocked.Length > 0 || !GameManager.Pay(f.Cost)) return false;
            o.level++;
            LevelSystem.AddEp(20 + f.Level * 6, FarmGridManager.WorldOf(o));
            EventBus.RaiseProgress("upgrade", o.id, 1);
            EventBus.RaiseObject(o);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }
    }
}
