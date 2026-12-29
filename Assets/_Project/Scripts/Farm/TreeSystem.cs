using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Obstbäume: einmal gepflanzt, tragen sie immer wieder. Reife Früchte sind direkt am Baum zu sehen.</summary>
    public class TreeSystem : FarmObject
    {
        private bool shownRipe;

        protected override void Build() { if (Art.Wind != null) body.sharedMaterial = Art.Wind; }

        public static bool IsRipe(PlacedObject o) { return o.ready > 0 && o.ready <= GameTime.Now; }

        public static void Plant(PlacedObject o)
        {
            TreeData t = GameDatabase.Tree(o.id.Substring(5));
            o.start = GameTime.Now;
            o.ready = o.start + t.growSeconds;
        }

        public static bool Harvest(PlacedObject o)
        {
            TreeData t = GameDatabase.Tree(o.id.Substring(5));
            if (t == null || !IsRipe(o)) return false;
            float want = t.amount * (o.zone == 2 ? 1.15f : o.zone == 10 ? 1.25f : 1f);
            int n = Mathf.FloorToInt(want) + (Random.value < want - Mathf.Floor(want) ? 1 : 0);
            o.start = GameTime.Now;
            o.ready = o.start + t.seconds;
            InventoryManager.Add(t.fruit, n);
            Vector3 at = FarmGridManager.WorldOf(o) + new Vector3(0f, 0.8f, 0f);
            EventBus.RaiseGained(t.fruit, n, at);
            LevelSystem.AddEp(t.ep, at);
            GameManager.Count("collect", n);
            EventBus.RaiseProgress("collect", t.fruit, n);
            EventBus.RaiseObject(o);
            GameManager.SaveSoon();
            return true;
        }

        public override void Refresh()
        {
            base.Refresh();
            shownRipe = IsRipe(Data);
            long now = GameTime.Now;
            TreeData t = GameDatabase.Tree(Def.Key);
            bool young = Data.ready > now && t != null && Data.ready - Data.start == t.growSeconds;
            float grown = young ? Mathf.Clamp01((now - Data.start) / (float)t.growSeconds) : 1f;
            body.transform.localScale = Vector3.one * Mathf.Lerp(0.55f, 1f, grown);
        }

        protected override void Tick()
        {
            bool ripe = IsRipe(Data);
            if (ripe != shownRipe) { Refresh(); CozyTween.Pop(transform, 0.92f, 0.4f); }
            else if (!ripe && Random.value < 0.03f) Refresh();
        }

        protected override string BubbleIcon() { return IsRipe(Data) ? "item_" + GameDatabase.Tree(Def.Key).fruit : ""; }
    }
}
