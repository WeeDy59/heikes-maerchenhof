using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Alle Regeln rund ums Säen, Gießen, Düngen und Ernten.</summary>
    public static class CropSystem
    {
        public static int Cells(PlacedObject o) { return o.id == "plot_2x2" ? 4 : o.id == "plot_1x2" ? 2 : 1; }
        public static int SeedsNeeded(PlacedObject o) { return o.id == "plot_2x2" ? 3 : Cells(o); }
        public static bool IsPlot(PlacedObject o) { return o != null && o.id.StartsWith("plot_"); }
        public static bool IsEmpty(PlacedObject o) { return IsPlot(o) && string.IsNullOrEmpty(o.crop); }
        public static bool IsRipe(PlacedObject o) { return IsPlot(o) && !string.IsNullOrEmpty(o.crop) && o.ready <= GameTime.Now; }
        public static bool IsGrowing(PlacedObject o) { return IsPlot(o) && !string.IsNullOrEmpty(o.crop) && o.ready > GameTime.Now; }

        public static int Stage(PlacedObject o)
        {
            if (string.IsNullOrEmpty(o.crop)) return -1;
            long now = GameTime.Now;
            if (o.ready <= now) return 3;
            float t = (now - o.start) / Mathf.Max(1f, o.ready - o.start);
            return t < 0.2f ? 0 : t < 0.55f ? 1 : 2;
        }

        public static bool IsUnlocked(CropData c)
        {
            if (c.storyOnly) return GameManager.Save.chapter > 10 || StoryManager.CurrentGoalTargets(c.id);
            return c.level <= GameManager.Save.level;
        }

        public static int GrowSeconds(CropData c, int zone)
        {
            float s = c.seconds;
            if (c.magic && (zone == 3 || zone == 6)) s *= 0.8f;
            if (c.magic && zone == 12) s *= 0.75f;
            return Mathf.Max(5, Mathf.RoundToInt(s));
        }

        public static bool Sow(PlacedObject o, string cropId)
        {
            CropData c = GameDatabase.Crop(cropId);
            if (c == null || !IsEmpty(o) || !IsUnlocked(c)) return false;
            int cost = c.seedCost * SeedsNeeded(o);
            // Niemand bleibt je stecken: Ist der Beutel leer, schenkt Pünktchen die Walderdbeeren.
            if (cropId == "walderdbeere" && !GameManager.CanPay(cost)) cost = 0;
            if (!GameManager.Pay(cost))
            {
                EventBus.RaiseToast("Für diese Samen fehlen noch ein paar Hof-Taler.", "icon_taler");
                return false;
            }
            o.crop = o.lastCrop = cropId;
            o.start = GameTime.Now;
            o.ready = o.start + GrowSeconds(c, o.zone);
            o.watered = o.fertilized = o.doubled = false;
            if (LevelSystem.Share >= 1f) GameManager.Save.lastCrop = cropId;
            GameManager.Count("plant", Cells(o));
            EventBus.RaiseProgress("plant", cropId, 1);
            if (GameTime.Frozen == 0 && TimeManager.Instance != null && TimeManager.Instance.Raining) ApplyWater(o);
            Changed(o);
            return true;
        }

        private static void ApplyWater(PlacedObject o)
        {
            CropData c = GameDatabase.Crop(o.crop);
            if (c == null) return;
            o.watered = true;
            o.ready = System.Math.Max(GameTime.Now, o.ready - Mathf.RoundToInt(GrowSeconds(c, o.zone) * 0.25f));
        }

        public static int TankSize { get { return GameManager.Save.repairs.Contains("brunnen") ? 60 : 30; } }

        /// <summary>Gießt ein Beet. Helfer bringen ihre eigene Kanne mit.</summary>
        public static bool Water(PlacedObject o, bool ownCan = false)
        {
            if (!IsGrowing(o) || o.watered) return false;
            SaveData s = GameManager.Save;
            if (!ownCan && s.water <= 0)
            {
                s.water = TankSize;
                EventBus.RaiseToast("Du hast frisches Wasser geschöpft.", "icon_wasser");
            }
            if (!ownCan) s.water--;
            ApplyWater(o);
            GameManager.Count("water", 1);
            LevelSystem.AddEp(1);
            EventBus.RaiseProgress("water", o.crop, 1);
            EventBus.RaiseWallet();
            Changed(o);
            return true;
        }

        public static void RefillTank()
        {
            GameManager.Save.water = TankSize;
            EventBus.RaiseWallet();
        }

        /// <summary>Regen: gießt alle Pflanzen in allen Gebieten, ganz umsonst.</summary>
        public static void WaterEverything()
        {
            foreach (PlacedObject o in GameManager.Save.objects)
                if (IsGrowing(o) && !o.watered) { ApplyWater(o); EventBus.RaiseObject(o); }
        }

        public static bool Fertilize(PlacedObject o, string item)
        {
            if (string.IsNullOrEmpty(o.crop) || InventoryManager.Count(item) <= 0) return false;
            CropData c = GameDatabase.Crop(o.crop);
            switch (item)
            {
                case "hofmist":
                    if (!IsGrowing(o) || o.fertilized) return false;
                    o.fertilized = true;
                    o.ready = System.Math.Max(GameTime.Now, o.ready - Mathf.RoundToInt(GrowSeconds(c, o.zone) * 0.15f));
                    break;
                case "feenduenger":
                    if (!IsGrowing(o)) return false;
                    o.ready = GameTime.Now;
                    break;
                case "zaubergiesskanne":
                    if (o.doubled) return false;
                    o.doubled = true;
                    break;
                default: return false;
            }
            InventoryManager.Remove(item, 1);
            Changed(o);
            return true;
        }

        public static int ExpectedYield(PlacedObject o, CropData c, bool roll)
        {
            float n = c.yieldAmount * (o.id == "plot_2x2" ? 3f : o.id == "plot_1x2" ? 1.75f : 1f);
            if (o.zone == 2 && c.berry || o.zone == 7 && !c.berry && !c.magic) n *= 1.15f;
            if (c.magic && (o.zone == 3 || o.zone == 6)) n *= 1.15f;
            if (c.magic && o.zone == 12) n *= 1.25f;
            if (o.doubled) n *= 2f;
            int whole = Mathf.FloorToInt(n + 0.001f);
            return roll && Random.value < n - whole ? whole + 1 : whole;
        }

        public static bool Harvest(PlacedObject o)
        {
            if (!IsRipe(o)) return false;
            CropData c = GameDatabase.Crop(o.crop);
            if (c == null) { o.crop = ""; return false; }
            int n = ExpectedYield(o, c, true);
            string id = o.crop;
            o.crop = "";
            o.start = o.ready = 0;
            o.watered = o.fertilized = o.doubled = false;
            InventoryManager.Add(id, n);
            Vector3 at = FarmGridManager.WorldOf(o);
            EventBus.RaiseGained(id, n, at);
            LevelSystem.AddEp(Mathf.RoundToInt(c.ep * (Cells(o) == 4 ? 3f : Cells(o) == 2 ? 1.8f : 1f)), at);
            GameManager.Count("harvest", n);
            EventBus.RaiseProgress("harvest", id, n);
            Changed(o);
            return true;
        }

        private static void Changed(PlacedObject o)
        {
            EventBus.RaiseObject(o);
            GameManager.SaveSoon();
        }
    }
}
