using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Verwaltet alles, was auf dem Rautenraster steht: prüfen, bauen, verschieben, drehen, einlagern, verkaufen.
    /// Die Regeln arbeiten nur auf dem Spielstand; die Bilder gleichen sich danach von selbst an.
    /// </summary>
    public class FarmGridManager : MonoBehaviour
    {
        public static FarmGridManager Instance { get; private set; }

        private readonly Dictionary<int, FarmObject> views = new Dictionary<int, FarmObject>();
        private int hidden = -1;

        private void Awake() { Instance = this; }

        private void OnEnable()
        {
            EventBus.FarmChanged += Sync;
            EventBus.ObjectChanged += OnObject;
        }

        private void OnDisable()
        {
            EventBus.FarmChanged -= Sync;
            EventBus.ObjectChanged -= OnObject;
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        public IEnumerable<FarmObject> Views { get { return views.Values; } }

        public FarmObject View(int uid)
        {
            FarmObject v;
            return views.TryGetValue(uid, out v) ? v : null;
        }

        private void OnObject(PlacedObject o)
        {
            FarmObject v = View(o.uid);
            if (v == null) return;
            v.Refresh();
            v.Bounce();
        }

        /// <summary>Gleicht Bilder und Spielstand des aktuellen Gebiets ab.</summary>
        public void Sync()
        {
            if (!GameManager.Ready) return;
            int zone = GameManager.Save.currentZone;
            var alive = new HashSet<int>();
            foreach (PlacedObject o in GameManager.Save.objects)
            {
                if (o.zone != zone) continue;
                alive.Add(o.uid);
                FarmObject v;
                if (!views.TryGetValue(o.uid, out v) || v == null)
                {
                    v = FarmObject.Create(o, transform);
                    views[o.uid] = v;
                    if (Time.timeSinceLevelLoad > 1f) CozyTween.Pop(v.transform, 0.6f, 0.4f);
                }
                else
                {
                    v.Reposition();
                    v.Refresh();
                }
            }
            foreach (int uid in new List<int>(views.Keys))
            {
                if (alive.Contains(uid)) continue;
                if (views[uid] != null) Destroy(views[uid].gameObject);
                views.Remove(uid);
            }
        }

        public void Hide(int uid)
        {
            if (hidden >= 0 && View(hidden) != null) View(hidden).gameObject.SetActive(true);
            hidden = uid;
            if (uid >= 0 && View(uid) != null) View(uid).gameObject.SetActive(false);
        }

        /// <summary>Was liegt unter dem Finger? Erst hohe Bilder von vorn nach hinten, dann das Feld selbst.</summary>
        public FarmObject Pick(Vector2 world)
        {
            int gx, gy;
            IsoGrid.ToCell(world, out gx, out gy);
            PlacedObject direct = At(GameManager.Save.currentZone, gx, gy);
            FarmObject ground = direct != null ? View(direct.uid) : null;
            // Zuerst zählt nur, was man wirklich sieht. Sonst schnappt ein großes Gebäude dem Nachbarn dahinter den Tipp weg.
            FarmObject best = Topmost(world, ground, true);
            return best != null ? best : Topmost(world, ground, false);
        }

        private FarmObject Topmost(Vector2 world, FarmObject best, bool exact)
        {
            foreach (FarmObject v in views.Values)
            {
                if (v == null || !v.gameObject.activeSelf || !(exact ? v.HitsShape(world) : v.HitsTall(world))) continue;
                if (best == null || best.Def.Flat && best.Def.Kind != BuildKind.Plot || v.Order > best.Order && !(best.Def.Kind == BuildKind.Plot && v.Def.Kind != BuildKind.Plot && v.Def.W == 1)) best = v;
            }
            return best;
        }

        // ------------------------------------------------------------------ Regeln (nur Spielstand)

        public static Vector3 WorldOf(PlacedObject o)
        {
            int w, h;
            BuildCatalog.Size(BuildCatalog.Get(o.id), o.rotated, out w, out h);
            Vector2 c = IsoGrid.Center(o.gx, o.gy, w, h);
            return new Vector3(c.x, c.y, 0f);
        }

        public static bool Covers(PlacedObject o, int gx, int gy)
        {
            int w, h;
            BuildCatalog.Size(BuildCatalog.Get(o.id), o.rotated, out w, out h);
            return gx >= o.gx && gx < o.gx + w && gy >= o.gy && gy < o.gy + h;
        }

        public static PlacedObject At(int zone, int gx, int gy, int ignore = -1)
        {
            foreach (PlacedObject o in GameManager.Save.objects)
                if (o.zone == zone && o.uid != ignore && Covers(o, gx, gy)) return o;
            return null;
        }

        public static bool CellFree(int zone, int gx, int gy, int ignore = -1)
        {
            return IsoGrid.InField(zone, gx, gy) && ZoneManager.IsParcelFree(zone, IsoGrid.Parcel(gx, gy)) && At(zone, gx, gy, ignore) == null;
        }

        public static bool CanPlace(BuildDef d, int zone, int gx, int gy, bool rotated, int ignore = -1)
        {
            int w, h;
            BuildCatalog.Size(d, rotated, out w, out h);
            for (int x = 0; x < w; x++)
                for (int y = 0; y < h; y++)
                    if (!CellFree(zone, gx + x, gy + y, ignore)) return false;
            return true;
        }

        public static bool FindSpot(BuildDef d, int zone, Vector2 near, out int gx, out int gy)
        {
            gx = gy = 0;
            float best = float.MaxValue;
            for (int x = IsoGrid.Min; x <= IsoGrid.Max; x++)
            {
                for (int y = IsoGrid.Min; y <= IsoGrid.Max; y++)
                {
                    if (!IsoGrid.InField(zone, x, y)) continue;
                    float dist = (IsoGrid.Center(x, y, d.W, d.H) - near).sqrMagnitude;
                    if (dist >= best || !CanPlace(d, zone, x, y, false)) continue;
                    best = dist;
                    gx = x;
                    gy = y;
                }
            }
            return best < float.MaxValue;
        }

        public static int CountOf(string id) { return GameManager.Save.objects.FindAll(o => o.id == id).Count; }
        public static int StoredCount(string id) { ItemStack s = GameManager.Save.storage.Find(x => x.id == id); return s == null ? 0 : s.count; }

        /// <summary>Preis für das nächste Exemplar; weitere Ställe der gleichen Art kosten etwas mehr.</summary>
        public static int CostOf(BuildDef d)
        {
            if (d.Kind != BuildKind.Stable) return d.Cost;
            return Mathf.RoundToInt(d.Cost * (1f + 0.8f * CountOf(d.Id)));
        }

        public static string WhyNot(BuildDef d)
        {
            SaveData s = GameManager.Save;
            if (d.Level > s.level && StoredCount(d.Id) == 0) return "Ab Level " + d.Level;
            if (CountOf(d.Id) + StoredCount(d.Id) >= d.Max && StoredCount(d.Id) == 0) return "Schon gebaut";
            if (StoredCount(d.Id) == 0 && !GameManager.CanPay(CostOf(d), d.Stars)) return "Noch etwas sparen";
            return "";
        }

        public static PlacedObject Place(BuildDef d, int zone, int gx, int gy, bool rotated)
        {
            if (WhyNot(d).Length > 0 || !CanPlace(d, zone, gx, gy, rotated)) return null;
            SaveData s = GameManager.Save;
            var o = new PlacedObject { uid = s.nextUid++, id = d.Id, zone = zone, gx = gx, gy = gy, rotated = rotated };
            ItemStack stored = s.storage.Find(x => x.id == d.Id);
            if (stored != null)
            {
                stored.count--;
                o.level = Mathf.Max(1, StoredLevel(d.Id));
                if (stored.count <= 0) s.storage.Remove(stored);
            }
            else GameManager.Pay(CostOf(d), d.Stars);
            if (d.Kind == BuildKind.Tree) TreeSystem.Plant(o);
            if (d.Id == "kompost") o.start = GameTime.Now;
            s.objects.Add(o);
            GameManager.Count("build:" + (d.Kind == BuildKind.Decoration ? "deko" : d.Id), 1);
            EventBus.RaiseProgress("build", d.Id, 1);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return o;
        }

        /// <summary>Ausbaustufen bleiben beim Einlagern erhalten.</summary>
        private static int StoredLevel(string id)
        {
            ItemStack lv = GameManager.Save.counters.Find(c => c.id == "stufe:" + id);
            int v = lv == null ? 1 : lv.count;
            if (lv != null) GameManager.Save.counters.Remove(lv);
            return v;
        }

        public static bool Move(PlacedObject o, int gx, int gy, bool rotated)
        {
            if (!CanPlace(BuildCatalog.Get(o.id), GameManager.Save.currentZone, gx, gy, rotated, o.uid)) return false;
            o.zone = GameManager.Save.currentZone;
            o.gx = gx;
            o.gy = gy;
            o.rotated = rotated;
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        /// <summary>Darf das Ding gerade weggeräumt werden? Volle Beete, Ställe und Öfen möchten erst fertig werden.</summary>
        public static string WhyNotRemove(PlacedObject o)
        {
            if (o.id == "haus" || o.id == "brunnen") return "Das gehört fest zu deinem Hof. Verschieben kannst du es aber!";
            if (!string.IsNullOrEmpty(o.crop)) return "Hier wächst gerade noch etwas.";
            if (o.jobs.Count > 0) return "Hier wird gerade noch gearbeitet.";
            if (o.id.StartsWith("stall_") && o.ready > 0) return "Die Tiere sind gerade beim Essen.";
            return "";
        }

        public static bool Store(PlacedObject o)
        {
            string why = WhyNotRemove(o);
            if (why.Length > 0) { EventBus.RaiseToast(why, "icon_schloss"); return false; }
            SaveData s = GameManager.Save;
            s.objects.Remove(o);
            ItemStack e = s.storage.Find(x => x.id == o.id);
            if (e == null) { e = new ItemStack { id = o.id }; s.storage.Add(e); }
            e.count++;
            if (o.level > 1) s.counters.Add(new ItemStack { id = "stufe:" + o.id, count = o.level });
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        public static int SellValue(BuildDef d) { return d.Cost / 2; }

        public static bool Sell(PlacedObject o)
        {
            string why = WhyNotRemove(o);
            if (why.Length > 0) { EventBus.RaiseToast(why, "icon_schloss"); return false; }
            BuildDef d = BuildCatalog.Get(o.id);
            Vector3 at = WorldOf(o);
            GameManager.Save.objects.Remove(o);
            GameManager.Earn(SellValue(d), d.Stars / 2);
            EventBus.RaiseGained("taler", SellValue(d), at);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        // ------------------------------------------------------------------ Hindernisse

        public static bool Clear(PlacedObject o)
        {
            if (ForageSystem.IsFind(o)) return ForageSystem.Pick(o);
            BuildDef d = BuildCatalog.Get(o.id);
            if (d == null || d.Kind != BuildKind.Obstacle) return false;
            if (!GameManager.Pay(d.Cost)) { EventBus.RaiseToast("Dafür fehlen noch " + (d.Cost - GameManager.Save.taler) + " Hof-Taler.", "icon_taler"); return false; }
            Vector3 at = WorldOf(o);
            GameManager.Save.objects.Remove(o);
            LevelSystem.AddEp(3 + GameManager.Save.level / 2, at);
            GameManager.Count("clear", 1);
            StoryManager.Found(1);
            if (o.id == "obst_unkraut") { InventoryManager.Add("hofmist", 1); EventBus.RaiseGained("hofmist", 1, at); }
            else if (Random.value < 0.2f) { InventoryManager.Add("feenduenger", 1); EventBus.RaiseGained("feenduenger", 1, at); }
            EventBus.RaiseProgress("clear", o.id, 1);
            EventBus.RaiseFarm();
            GameManager.SaveSoon();
            return true;
        }

        public static int ObstacleCount() { return GameManager.Save.objects.FindAll(o => o.id.StartsWith("obst_") && !ForageSystem.IsFind(o)).Count; }

        /// <summary>Lässt etwas Unkraut nachwachsen (nur auf freien Feldern).</summary>
        public static int GrowObstacles(int zone, int amount)
        {
            string[] ids = { "obst_unkraut", "obst_unkraut", "obst_stein", "obst_stumpf" };
            SaveData s = GameManager.Save;
            int done = 0;
            for (int t = 0; t < amount * 60 && done < amount; t++)
            {
                int x = Random.Range(IsoGrid.Min, IsoGrid.Max + 1);
                int y = Random.Range(IsoGrid.Min, IsoGrid.Max + 1);
                if (!CellFree(zone, x, y)) continue;
                s.objects.Add(new PlacedObject { uid = s.nextUid++, id = ids[Random.Range(0, ids.Length)], zone = zone, gx = x, gy = y });
                done++;
            }
            if (done > 0) EventBus.RaiseFarm();
            return done;
        }

        /// <summary>Sorgt dafür, dass Aufräum-Aufgaben immer lösbar sind – notfalls wächst in mehreren Gebieten etwas nach.</summary>
        public static void EnsureObstacles(int needed)
        {
            foreach (ZoneState z in GameManager.Save.zones)
            {
                int missing = needed - ObstacleCount();
                if (missing <= 0) return;
                if (z.open) GrowObstacles(z.id, missing);
            }
        }
    }
}
