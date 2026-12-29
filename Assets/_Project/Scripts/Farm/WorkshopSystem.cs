using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Werkstuben mit Warteschlange: Zutaten hinein, ein wenig Geduld, Leckereien heraus.</summary>
    public class WorkshopSystem : FarmObject
    {
        public static int Slots(PlacedObject o)
        {
            int n = 2 + o.level;
            if (o.id == "muehle" && GameManager.Save.objects.Exists(x => x.id == "silo")) n += 2;
            return n;
        }

        public static float Speed(PlacedObject o) { return (1f + (o.level - 1) * 0.2f) * (o.zone == 9 ? 1.25f : 1f); }
        public static int Seconds(PlacedObject o, RecipeData r) { return Mathf.Max(5, Mathf.RoundToInt(r.seconds / Speed(o))); }
        public static int UpgradeCost(PlacedObject o) { return GameDatabase.Workshop(o.id).cost * (o.level == 1 ? 3 : 8); }
        public static int UpgradeLevel(PlacedObject o) { return GameDatabase.Workshop(o.id).level + o.level * 5; }

        public static List<RecipeData> Recipes(string workshop) { return GameDatabase.Workshops.recipes.FindAll(r => r.workshop == workshop); }

        public static bool HasIngredients(RecipeData r)
        {
            foreach (Ingredient i in r.ingredients) if (InventoryManager.Count(i.item) < i.amount) return false;
            return true;
        }

        public static bool Start(PlacedObject o, RecipeData r)
        {
            if (r.level > GameManager.Save.level) return false;
            if (o.jobs.Count >= Slots(o)) { EventBus.RaiseToast("Hier ist gerade alles belegt.", "icon_uhr"); return false; }
            if (!HasIngredients(r)) { EventBus.RaiseToast("Dafür fehlen noch Zutaten.", "icon_scheune"); return false; }
            foreach (Ingredient i in r.ingredients) InventoryManager.Remove(i.item, i.amount);
            long begin = GameTime.Now;
            foreach (CraftJob j in o.jobs) if (j.ready > begin) begin = j.ready;
            o.jobs.Add(new CraftJob { recipe = r.id, start = begin, ready = begin + Seconds(o, r) });
            EventBus.RaiseObject(o);
            GameManager.SaveSoon();
            return true;
        }

        public static int ReadyCount(PlacedObject o)
        {
            long now = GameTime.Now;
            int n = 0;
            foreach (CraftJob j in o.jobs) if (j.ready <= now) n++;
            return n;
        }

        public static bool Collect(PlacedObject o)
        {
            long now = GameTime.Now;
            bool any = false;
            Vector3 at = FarmGridManager.WorldOf(o) + new Vector3(0f, 1f, 0f);
            foreach (CraftJob j in o.jobs.ToArray())
            {
                if (j.ready > now) continue;
                o.jobs.Remove(j);
                RecipeData r = GameDatabase.Recipe(j.recipe);
                if (r == null) continue;
                any = true;
                InventoryManager.Add(r.id, r.amount);
                EventBus.RaiseGained(r.id, r.amount, at);
                LevelSystem.AddEp(r.ep, at);
                GameManager.Count("craft", r.amount);
                EventBus.RaiseProgress("craft", r.id, r.amount);
            }
            if (!any) return false;
            EventBus.RaiseObject(o);
            GameManager.SaveSoon();
            return true;
        }

        public bool Working
        {
            get
            {
                long now = GameTime.Now;
                foreach (CraftJob j in Data.jobs) if (j.ready > now) return true;
                return false;
            }
        }

        private float smoke;

        protected override void Animate(float dt)
        {
            base.Animate(dt);
            smoke -= dt;
            if (smoke > 0f) return;
            smoke = 0.7f;
            if (Working && ParticleEffectsManager.Instance != null && Data.id != "muehle")
                ParticleEffectsManager.Instance.Smoke(transform.position + new Vector3(-0.3f, body.sprite != null ? body.sprite.bounds.max.y * 0.95f : 2f, 0f));
        }

        protected override string BubbleIcon()
        {
            long now = GameTime.Now;
            foreach (CraftJob j in Data.jobs) if (j.ready <= now) return "item_" + j.recipe;
            return "";
        }
    }
}
