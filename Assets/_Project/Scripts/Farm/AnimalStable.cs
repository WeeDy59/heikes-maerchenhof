using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Ställe: füttern, streicheln, Produkte sammeln. Die Tiere spazieren, blinzeln und picken.</summary>
    public class AnimalStable : FarmObject
    {
        private class Walker
        {
            public SpriteRenderer Sprite;
            public Vector2 Pos, Target;
            public float Wait, Phase, Speed;
            public bool Eating;
        }

        private readonly List<Walker> animals = new List<Walker>();
        private int shownLevel;

        public static AnimalData Kind(PlacedObject o) { return GameDatabase.Animal(o.id.Substring(6)); }
        public static bool IsHungry(PlacedObject o) { return o.ready == 0; }
        public static bool IsReady(PlacedObject o) { return o.ready > 0 && o.ready <= GameTime.Now; }
        public static int FeedNeeded(PlacedObject o) { return o.level; }
        public static int UpgradeCost(PlacedObject o) { return Kind(o).cost * (o.level == 1 ? 3 : 7); }
        public static int UpgradeLevel(PlacedObject o) { return Kind(o).level + o.level * 4; }

        public static bool Feed(PlacedObject o)
        {
            AnimalData a = Kind(o);
            if (!IsHungry(o)) return false;
            if (!InventoryManager.Remove(a.feed, FeedNeeded(o)))
            {
                EventBus.RaiseToast("Dafür brauchst du " + FeedNeeded(o) + "x " + GameDatabase.ItemName(a.feed) + " aus der Mühle.", "item_" + a.feed);
                return false;
            }
            o.start = GameTime.Now;
            o.ready = o.start + a.seconds;
            GameManager.Count("feed", 1);
            LevelSystem.AddEp(2, FarmGridManager.WorldOf(o));
            EventBus.RaiseProgress("feed", a.id, 1);
            EventBus.RaiseObject(o);
            GameManager.SaveSoon();
            return true;
        }

        public static bool Collect(PlacedObject o)
        {
            if (!IsReady(o)) return false;
            AnimalData a = Kind(o);
            float want = (a.amount + (o.level - 1)) * (o.zone == 5 || o.zone == 11 ? 1.2f : 1f);
            int n = Mathf.FloorToInt(want) + (Random.value < want - Mathf.Floor(want) ? 1 : 0);
            o.start = o.ready = 0;
            InventoryManager.Add(a.product, n);
            InventoryManager.Add("hofmist", 1);
            Vector3 at = FarmGridManager.WorldOf(o) + new Vector3(0f, 0.6f, 0f);
            EventBus.RaiseGained(a.product, n, at);
            EventBus.RaiseGained("hofmist", 1, at + new Vector3(0.5f, 0f, 0f));
            LevelSystem.AddEp(a.ep + (o.level - 1) * a.ep / 3, at);
            GameManager.Count("collect", n);
            EventBus.RaiseProgress("collect", a.product, n);
            EventBus.RaiseObject(o);
            GameManager.SaveSoon();
            return true;
        }

        public static bool CanPet(PlacedObject o) { return GameTime.Now - o.lastPet >= 45; }

        /// <summary>Streicheln geht immer; gezählt wird es, sobald die Tiere wieder Lust darauf haben.</summary>
        public static bool Pet(PlacedObject o)
        {
            AnimalData a = Kind(o);
            AudioManager.PlayAnimal(a.id);
            Vector3 at = FarmGridManager.WorldOf(o);
            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Hearts(at + new Vector3(0f, 0.7f, 0f));
            if (!CanPet(o)) return false;
            o.lastPet = GameTime.Now;
            GameManager.Count("pet", 1);
            LevelSystem.AddEp(2, at);
            EventBus.RaiseToast(a.petText, "ani_" + a.id + "_1");
            EventBus.RaiseProgress("pet", a.id, 1);
            GameManager.SaveSoon();
            return true;
        }

        public override void Refresh()
        {
            base.Refresh();
            if (shownLevel == Data.level) return;
            shownLevel = Data.level;
            while (animals.Count < Data.level + 1)
            {
                var w = new Walker { Sprite = NewSprite("Tier" + animals.Count, "ani_" + Def.Key + "_0", 0), Phase = Random.value * 10f, Speed = Random.Range(0.22f, 0.36f) };
                w.Pos = w.Target = Spot();
                animals.Add(w);
            }
        }

        private Vector2 Spot() { return IsoGrid.ToWorld(Random.Range(-0.75f, 0.75f), Random.Range(-0.75f, 0.25f)); }

        protected override void Animate(float dt)
        {
            base.Animate(dt);
            foreach (Walker w in animals)
            {
                w.Phase += dt;
                int frame = Mathf.Repeat(w.Phase, 3.7f) < 0.14f ? 1 : 0;
                if (w.Wait > 0f)
                {
                    w.Wait -= dt;
                    if (w.Eating) frame = Mathf.Repeat(w.Phase, 0.7f) < 0.4f ? 2 : 0;
                    if (w.Wait <= 0f) w.Target = Spot();
                }
                else
                {
                    Vector2 d = w.Target - w.Pos;
                    if (d.magnitude < 0.04f)
                    {
                        w.Wait = Random.Range(1.5f, 6f);
                        w.Eating = !IsHungry(Data) && Random.value < 0.6f;
                    }
                    else
                    {
                        w.Pos += d.normalized * Mathf.Min(d.magnitude, w.Speed * dt);
                        w.Sprite.flipX = d.x > 0f; // Die Tiere sind nach links schauend gemalt
                        frame = Mathf.Repeat(w.Phase, 0.36f) < 0.18f ? 3 : 4;
                    }
                }
                w.Sprite.sprite = Art.Get("ani_" + Def.Key + "_" + frame);
                w.Sprite.transform.localPosition = w.Pos;
                w.Sprite.sortingOrder = Order + 1 + Mathf.Clamp(Mathf.RoundToInt((0.7f - w.Pos.y) * 5f), 0, 8);
            }
        }

        protected override string BubbleIcon()
        {
            if (IsReady(Data)) return "item_" + Kind(Data).product;
            return IsHungry(Data) ? "icon_futter" : "";
        }
    }
}
