using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Gebiete, Landstücke und Wildnis: Hier wird aus dichtem Gestrüpp Stück für Stück ein Reich.</summary>
    public class ZoneManager : MonoBehaviour
    {
        public static ZoneManager Instance { get; private set; }

        private class Landmark
        {
            public string Id, Repair, Good, Broken;
            public int Zone;
            public Vector2 Pos;
        }

        private static readonly Landmark[] Landmarks =
        {
            new Landmark { Id = "bruecke", Repair = "bruecke", Good = "bld_bridge", Broken = "bld_bridge_broken", Zone = 1, Pos = new Vector2(3.25f, 5.87f) },
            new Landmark { Id = "obsthuette", Repair = "", Good = "bld_obsthuette", Broken = "", Zone = 2, Pos = new Vector2(-4.2f, 5.75f) },
            new Landmark { Id = "pilzhaus", Repair = "", Good = "bld_pilzhaus", Broken = "", Zone = 3, Pos = new Vector2(-3f, 5.75f) },
            new Landmark { Id = "quelle", Repair = "quelle", Good = "bld_quelle", Broken = "bld_quelle_alt", Zone = 4, Pos = new Vector2(-3.5f, 6.75f) },
            new Landmark { Id = "bootshaus", Repair = "bootshaus", Good = "bld_boathouse", Broken = "bld_boathouse_alt", Zone = 5, Pos = new Vector2(4.5f, 5.05f) },
            new Landmark { Id = "sternwarte", Repair = "sternwarte", Good = "bld_observatory", Broken = "bld_observatory_alt", Zone = 6, Pos = new Vector2(0f, 5.95f) },
            new Landmark { Id = "sonnenhaus", Repair = "", Good = "bld_sonnenhaus", Broken = "", Zone = 7, Pos = new Vector2(-4f, 5.7f) },
            new Landmark { Id = "riesenbaum", Repair = "", Good = "bld_riesenbaum", Broken = "", Zone = 8, Pos = new Vector2(2.6f, 6.75f) },
            new Landmark { Id = "schneehuette", Repair = "", Good = "bld_schneehuette", Broken = "", Zone = 9, Pos = new Vector2(3.8f, 5.75f) },
            new Landmark { Id = "apfelhaus", Repair = "", Good = "bld_apfelhaus", Broken = "", Zone = 10, Pos = new Vector2(-1.2f, 6.85f) },
            new Landmark { Id = "fischerhaus", Repair = "fischerhaus", Good = "bld_fischerhaus", Broken = "bld_fischerhaus_alt", Zone = 11, Pos = new Vector2(-4.6f, 5.0f) },
            new Landmark { Id = "feenbaum", Repair = "feenbaum", Good = "bld_feenbaum", Broken = "bld_feenbaum_alt", Zone = 12, Pos = new Vector2(1.4f, 6.3f) }
        };

        private SpriteRenderer background;
        private SpriteRenderer landmark;
        private Landmark shown;
        private Transform wildRoot;
        private readonly Dictionary<int, List<SpriteRenderer>> wild = new Dictionary<int, List<SpriteRenderer>>();
        private int shownZone = -1;

        private void Awake()
        {
            Instance = this;
            background = NewSprite("Landschaft", transform);
            background.sortingOrder = -30000;
            landmark = NewSprite("Wahrzeichen", transform);
            var go = new GameObject("Wildnis");
            go.transform.SetParent(transform, false);
            wildRoot = go.transform;
        }

        private static SpriteRenderer NewSprite(string name, Transform parent)
        {
            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            return go.AddComponent<SpriteRenderer>();
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        public void Show(int zone)
        {
            SaveData s = GameManager.Save;
            s.currentZone = zone;
            bool dry = zone == 4 && !s.repairs.Contains("quelle");
            background.sprite = Art.Get("zone_" + zone + (dry ? "_alt" : ""));
            if (Art.Water != null) background.sharedMaterial = Art.Water;
            shown = null;
            foreach (Landmark l in Landmarks) if (l.Zone == zone) shown = l;
            RefreshLandmark();
            if (shownZone != zone) BuildWild(zone);
            shownZone = zone;
            EventBus.RaiseZone(zone);
            EventBus.RaiseFarm();
        }

        public void RefreshLandmark()
        {
            landmark.enabled = shown != null;
            if (shown == null) return;
            bool ok = shown.Repair.Length == 0 || GameManager.Save.repairs.Contains(shown.Repair);
            landmark.sprite = Art.Get(ok ? shown.Good : shown.Broken);
            landmark.transform.position = new Vector3(shown.Pos.x, shown.Pos.y, 0f);
            landmark.sortingOrder = shown.Id == "bruecke" ? -9000 : IsoGrid.SortOrder(shown.Pos.y);
        }

        /// <summary>Kennung des Wahrzeichens unter dem Finger oder null.</summary>
        public string HitLandmark(Vector2 p)
        {
            if (shown == null || landmark.sprite == null) return null;
            Bounds b = landmark.sprite.bounds;
            Vector2 q = p - shown.Pos;
            return q.x > b.min.x + b.size.x * 0.15f && q.x < b.max.x - b.size.x * 0.2f && q.y > b.min.y * 0.6f && q.y < b.max.y ? shown.Id : null;
        }

        public Vector2 LandmarkPosition { get { return shown != null ? shown.Pos : Vector2.zero; } }

        // ------------------------------------------------------------------ Wildnis

        private static readonly int[] Usual = { 1, 2, 5, 1, 2, 5, 5, 0, 3, 4, 1, 2 }, DeepWood = { 0, 2, 0, 1, 2, 4, 0, 2, 3, 4, 0, 2 }, Meadow = { 5, 5, 1, 5, 2, 5, 5, 0, 3, 5, 1, 5 };

        private void BuildWild(int zone)
        {
            foreach (List<SpriteRenderer> l in wild.Values) foreach (SpriteRenderer r in l) if (r != null) Destroy(r.gameObject);
            wild.Clear();
            for (int p = 0; p < IsoGrid.Columns * IsoGrid.Rows; p++) wild[p] = new List<SpriteRenderer>();
            for (int x = IsoGrid.Min; x <= IsoGrid.Max; x++)
            {
                for (int y = IsoGrid.Min; y <= IsoGrid.Max; y++)
                {
                    int parcel = IsoGrid.Parcel(x, y);
                    if (parcel < 0 || !IsoGrid.InField(zone, x, y) || IsParcelFree(zone, parcel)) continue;
                    int h = Mix(zone, x, y);
                    if (h % 100 >= (zone >= 7 ? 80 : 72)) continue; // hinter dem Hof ist es noch dichter zugewachsen
                    // Büsche, Farne und hohes Gras überwiegen; Bäumchen, Felsen und Stämme setzen Akzente.
                    int[] mix = zone == 8 || zone == 12 ? DeepWood : zone == 7 || zone == 11 ? Meadow : Usual;
                    SpriteRenderer r = NewSprite("Wild", wildRoot);
                    r.sprite = Art.Get((zone == 9 ? "wild_schnee_" : zone == 12 ? "wild_fee_" : "wild_") + mix[h / 100 % mix.Length]);
                    if (Art.Wind != null) r.sharedMaterial = Art.Wind;
                    Vector2 w = IsoGrid.ToWorld(x, y);
                    r.transform.position = new Vector3(w.x + (h / 7 % 21 - 10) * 0.016f, w.y + (h / 11 % 21 - 10) * 0.008f, 0f);
                    r.flipX = h / 13 % 2 == 0;
                    r.sortingOrder = IsoGrid.SortOrder(r.transform.position.y);
                    if (zone == 3 || zone == 6) r.color = new Color(0.86f, 0.88f, 1f, 1f);
                    else if (zone == 7 || zone == 11) r.color = new Color(1f, 0.96f, 0.72f, 1f);
                    wild[parcel].Add(r);
                }
            }
        }

        /// <summary>Gut durchmischter Zufall je Feld, damit die Wildnis natürlich und nicht in Reihen wächst.</summary>
        private static int Mix(int zone, int x, int y)
        {
            unchecked
            {
                uint h = (uint)(zone * 73856093) ^ (uint)((x + 64) * 19349663) ^ (uint)((y + 64) * 83492791);
                h ^= h >> 15;
                h *= 2246822519u;
                h ^= h >> 13;
                h *= 3266489917u;
                h ^= h >> 16;
                return (int)(h & 0x7FFFFFFF);
            }
        }

        private void RemoveWild(int parcel)
        {
            List<SpriteRenderer> l;
            if (!wild.TryGetValue(parcel, out l)) return;
            int i = 0;
            foreach (SpriteRenderer r in l)
            {
                SpriteRenderer q = r;
                if (q == null) continue;
                CozyTween.Run(q.transform, "weg", 0.35f, Ease.InQuad, t => q.transform.localScale = Vector3.one * (1f - t), () => { if (q != null) Destroy(q.gameObject); }, 0.02f * i++);
            }
            l.Clear();
            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Leaves(IsoGrid.ParcelCenter(parcel), 26);
        }

        // ------------------------------------------------------------------ Regeln (nur Spielstand)

        public static ZoneState State(int zone) { return GameManager.Save.zones.Find(z => z.id == zone); }
        public static bool IsOpen(int zone) { ZoneState z = State(zone); return z != null && z.open; }
        public static bool IsParcelFree(int zone, int parcel) { ZoneState z = State(zone); return parcel >= 0 && z != null && z.open && z.freeParcels.Contains(parcel); }

        /// <summary>Selbst freigelegte Landstücke (ohne die geschenkten).</summary>
        public static int ClearedParcels { get { return GameManager.Counter("land"); } }

        public static int ParcelCost(int zone)
        {
            ZoneData d = GameDatabase.Zone(zone);
            int n = Mathf.Max(0, State(zone).freeParcels.Count - 3);
            float c = d.parcelCost * Mathf.Pow(1.28f, n);
            return c < 200f ? Mathf.RoundToInt(c / 5f) * 5 : Mathf.RoundToInt(c / 50f) * 50;
        }

        public static int ParcelLevel(int zone)
        {
            ZoneData d = GameDatabase.Zone(zone);
            return d.parcelLevel + Mathf.Max(0, State(zone).freeParcels.Count - 3);
        }

        /// <summary>Freilegen geht nur neben bereits freiem Land.</summary>
        public static bool TouchesFreeLand(int zone, int parcel)
        {
            int c = parcel % IsoGrid.Columns;
            int r = parcel / IsoGrid.Columns;
            foreach (int f in State(zone).freeParcels)
                if (Mathf.Abs(f % IsoGrid.Columns - c) + Mathf.Abs(f / IsoGrid.Columns - r) == 1) return true;
            return false;
        }

        public static bool ClearParcel(int zone, int parcel)
        {
            ZoneState z = State(zone);
            if (z == null || !z.open || parcel < 0 || z.freeParcels.Contains(parcel) || !TouchesFreeLand(zone, parcel)) return false;
            int paid = ParcelCost(zone);
            if (GameManager.Save.level < ParcelLevel(zone) || !GameManager.Pay(paid)) return false;
            z.freeParcels.Add(parcel);
            ForageSystem.Basket(zone, paid, IsoGrid.ParcelCenter(parcel));
            GameManager.Count("land", 1);
            LevelSystem.AddEp(10 + GameManager.Save.level * 2, IsoGrid.ParcelCenter(parcel));
            StoryManager.Found(3);
            FarmGridManager.GrowObstacles(zone, 2);
            if (Instance != null && Instance.shownZone == zone) Instance.RemoveWild(parcel);
            EventBus.RaiseProgress("land", "", 1);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        public static string WhyNotOpen(int zone)
        {
            ZoneData d = GameDatabase.Zone(zone);
            SaveData s = GameManager.Save;
            if (s.level < d.level) return "Ab Level " + d.level;
            if (s.chapter < d.chapter) return "Erst geht die Geschichte weiter.";
            if (zone == 2 && !s.repairs.Contains("bruecke")) return "Zuerst muss die Holzbrücke repariert werden.";
            if (d.needs > 1 && !IsOpen(d.needs)) return "Zuerst: " + GameDatabase.Zone(d.needs).name;
            if (!GameManager.CanPay(d.cost)) return "Es fehlen noch " + (d.cost - s.taler) + " Hof-Taler.";
            return "";
        }

        public static bool OpenZone(int zone)
        {
            if (IsOpen(zone) || WhyNotOpen(zone).Length > 0) return false;
            GameManager.Pay(GameDatabase.Zone(zone).cost);
            ZoneState z = State(zone);
            z.open = true;
            z.freeParcels = new List<int> { 5, 6, 9 };
            FarmGridManager.GrowObstacles(zone, 6);
            LevelSystem.AddEp(30 + GameDatabase.Zone(zone).level * 10);
            for (int i = 0; i < ForageSystem.PerZone; i++) ForageSystem.Grow(zone);
            EventBus.RaiseProgress("zone", zone.ToString(), 1);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        public static string WhyNotRepair(string id)
        {
            RepairData d = GameDatabase.Repair(id);
            SaveData s = GameManager.Save;
            if (s.level < d.level) return "Ab Level " + d.level;
            if (!GameManager.CanPay(d.cost)) return "Es fehlen noch " + (d.cost - s.taler) + " Hof-Taler.";
            return "";
        }

        public static bool Repair(string id)
        {
            SaveData s = GameManager.Save;
            if (s.repairs.Contains(id) || WhyNotRepair(id).Length > 0) return false;
            RepairData d = GameDatabase.Repair(id);
            GameManager.Pay(d.cost);
            s.repairs.Add(id);
            LevelSystem.AddEp(15 + d.level * 8);
            if (id == "brunnen") CropSystem.RefillTank();
            if (Instance != null) Instance.Show(s.currentZone);
            EventBus.RaiseProgress("repair", id, 1);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }
    }
}
