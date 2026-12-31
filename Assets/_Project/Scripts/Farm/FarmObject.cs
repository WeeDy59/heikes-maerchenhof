using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Sichtbarer Teil eines Hof-Dings. Spezielle Arten (Beet, Baum, Stall, Werkstube) erben hiervon.</summary>
    public class FarmObject : MonoBehaviour
    {
        public PlacedObject Data { get; private set; }
        public BuildDef Def { get; private set; }

        protected SpriteRenderer body;
        private SpriteRenderer bubble;
        private SpriteRenderer bubbleIcon;
        private string bubbleKey = "";
        private float tick;

        public int Order { get; private set; }

        public static FarmObject Create(PlacedObject data, Transform parent)
        {
            BuildDef def = BuildCatalog.Get(data.id);
            var go = new GameObject(data.id + "_" + data.uid);
            go.transform.SetParent(parent, false);
            FarmObject o;
            switch (def.Kind)
            {
                case BuildKind.Plot: o = go.AddComponent<PlotController>(); break;
                case BuildKind.Tree: o = go.AddComponent<TreeSystem>(); break;
                case BuildKind.Stable: o = go.AddComponent<AnimalStable>(); break;
                case BuildKind.Workshop: o = def.Id == "muehle" ? go.AddComponent<MillSystem>() : go.AddComponent<WorkshopSystem>(); break;
                default: o = go.AddComponent<FarmObject>(); break;
            }
            o.Data = data;
            o.Def = def;
            o.body = o.NewSprite("Bild", BuildCatalog.SpriteKey(def, data), 0);
            o.Build();
            o.Reposition();
            o.Refresh();
            return o;
        }

        protected virtual void Build() { }

        public void Reposition()
        {
            int w, h;
            BuildCatalog.Size(Def, Data.rotated, out w, out h);
            Vector2 c = IsoGrid.Center(Data.gx, Data.gy, w, h);
            transform.position = new Vector3(c.x, c.y, 0f);
            Order = Def.Flat ? -20000 + IsoGrid.SortOrder(c.y) / 10 : IsoGrid.SortOrder(c.y);
            body.sortingOrder = Order;
            Layout();
        }

        /// <summary>Kindbilder anordnen, sobald sich Platz oder Drehung geändert hat.</summary>
        protected virtual void Layout() { }

        public virtual void Refresh()
        {
            body.sprite = Art.Get(BuildCatalog.SpriteKey(Def, Data));
            UpdateBubble();
        }

        /// <summary>Schwebt gerade ein Symbol darüber, gibt es hier etwas zu tun.</summary>
        public bool Waiting { get { return !string.IsNullOrEmpty(bubbleKey); } }

        /// <summary>Symbol, das über dem Ding schwebt (leer = keines).</summary>
        protected virtual string BubbleIcon()
        {
            if (Data.id == "kompost" && CompostReady(Data) > 0) return "item_hofmist";
            if (Data.id == "brunnen" && !GameManager.Save.repairs.Contains("brunnen") && GameManager.Save.questIndex >= 4) return "icon_bauen";
            if (ForageSystem.IsFind(Data)) return "item_" + Data.crop;
            if (Data.id == LuckSystem.Id && LuckSystem.Ready) return "icon_geschenk";
            if (Data.id == "stand" && GameManager.Save.orders.Count > 0) return "icon_quest";
            return "";
        }

        protected virtual void Tick() { }

        private void Update()
        {
            Animate(Time.deltaTime);
            tick -= Time.deltaTime;
            if (tick > 0f) return;
            tick = 0.5f;
            Tick();
            UpdateBubble();
        }

        protected virtual void Animate(float dt)
        {
            if (bubble != null && bubble.gameObject.activeSelf)
                bubble.transform.localPosition = new Vector3(0f, BubbleHeight() + Mathf.Sin(Time.time * 2.2f + Data.uid) * 0.05f, 0f);
        }

        protected virtual float BubbleHeight()
        {
            Sprite s = body.sprite;
            return s == null ? 1f : Mathf.Max(0.55f, s.bounds.max.y * 0.86f + 0.35f);
        }

        protected void UpdateBubble()
        {
            string key = GameManager.Ready ? BubbleIcon() : "";
            if (key == bubbleKey) return;
            bubbleKey = key;
            if (bubble == null && key.Length > 0)
            {
                bubble = NewSprite("Blase", "fx_blase", 0);
                bubble.sortingOrder = 24000;
                bubbleIcon = NewSprite("Symbol", key, 0);
                bubbleIcon.transform.SetParent(bubble.transform, false);
                bubbleIcon.sortingOrder = 24001;
            }
            if (bubble == null) return;
            bubble.gameObject.SetActive(key.Length > 0);
            if (key.Length == 0) return;
            bubbleIcon.sprite = Art.Get(key);
            FitSprite(bubbleIcon, 0.5f);
            bubbleIcon.transform.localPosition = new Vector3(0f, 0.08f, 0f);
            CozyTween.Pop(bubble.transform);
        }

        public static void FitSprite(SpriteRenderer r, float size)
        {
            if (r.sprite == null) return;
            Vector3 b = r.sprite.bounds.size;
            float k = size / Mathf.Max(0.01f, Mathf.Max(b.x, b.y));
            r.transform.localScale = new Vector3(k, k, 1f);
        }

        protected SpriteRenderer NewSprite(string name, string key, int order)
        {
            var go = new GameObject(name);
            go.transform.SetParent(transform, false);
            var r = go.AddComponent<SpriteRenderer>();
            r.sprite = Art.Get(key);
            r.sortingOrder = order;
            return r;
        }

        /// <summary>Trifft ein Fingertipp das Bild? Blasen zählen ebenfalls.</summary>
        public bool HitsTall(Vector2 world)
        {
            if (Def.Flat || body.sprite == null) return false;
            Vector2 p = world - (Vector2)transform.position;
            if (bubble != null && bubble.gameObject.activeSelf && (p - (Vector2)bubble.transform.localPosition).sqrMagnitude < 0.2f) return true;
            Bounds b = body.sprite.bounds;
            float mx = b.size.x * 0.16f;
            return p.x > b.min.x + mx && p.x < b.max.x - mx && p.y > b.min.y * 0.7f && p.y < b.max.y * 0.9f;
        }

        /// <summary>Genauer als HitsTall: Nur der sichtbare Umriss zählt, nicht die durchsichtigen Ecken des Bildes.</summary>
        public bool HitsShape(Vector2 world)
        {
            if (!HitsTall(world)) return false;
            Vector2 p = world - (Vector2)transform.position;
            if (bubble != null && bubble.gameObject.activeSelf && (p - (Vector2)bubble.transform.localPosition).sqrMagnitude < 0.2f) return true;
            Vector2[] v = body.sprite.vertices;
            ushort[] t = body.sprite.triangles;
            for (int i = 0; i + 2 < t.Length; i += 3)
            {
                float a = Side(p, v[t[i]], v[t[i + 1]]), b = Side(p, v[t[i + 1]], v[t[i + 2]]), c = Side(p, v[t[i + 2]], v[t[i]]);
                if (a >= 0f && b >= 0f && c >= 0f || a <= 0f && b <= 0f && c <= 0f) return true;
            }
            return false;
        }

        private static float Side(Vector2 p, Vector2 a, Vector2 b) { return (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x); }

        public void SetTint(Color c)
        {
            foreach (SpriteRenderer r in GetComponentsInChildren<SpriteRenderer>(true)) r.color = c;
        }

        public void Bounce() { CozyTween.Punch(transform, 0.10f, 0.35f); }

        // ------------------------------------------------------------------ Komposthaufen

        public const int CompostSeconds = 900;

        public static int CompostReady(PlacedObject o)
        {
            if (o.start == 0) return 0;
            return (int)Mathf.Clamp((GameTime.Now - o.start) / CompostSeconds, 0, 6);
        }

        public static void CollectCompost(PlacedObject o)
        {
            int n = CompostReady(o);
            if (n <= 0) return;
            o.start = GameTime.Now;
            InventoryManager.Add("hofmist", n);
            EventBus.RaiseGained("hofmist", n, FarmGridManager.WorldOf(o));
            EventBus.RaiseObject(o);
        }
    }
}
