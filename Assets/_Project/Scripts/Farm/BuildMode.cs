using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Bau-Modus: Vorschau ziehen, drehen, hinstellen. Grüne Rauten heißen „passt“, rote „hier leider nicht“.</summary>
    public class BuildMode : MonoBehaviour
    {
        public static BuildMode Instance { get; private set; }

        public bool Active { get; private set; }
        public BuildDef Def { get; private set; }
        public PlacedObject Moving { get; private set; }
        public bool Valid { get; private set; }

        private int gx, gy;
        private bool rotated, dragging;
        private Vector2 grab;
        private SpriteRenderer ghost;
        private readonly List<SpriteRenderer> cells = new List<SpriteRenderer>();
        private readonly List<SpriteRenderer> grid = new List<SpriteRenderer>();

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }

        private SpriteRenderer New(string name, string key, int order)
        {
            var go = new GameObject(name);
            go.transform.SetParent(transform, false);
            var r = go.AddComponent<SpriteRenderer>();
            r.sprite = Art.Get(key);
            r.sortingOrder = order;
            return r;
        }

        public void StartBuild(BuildDef d)
        {
            string why = FarmGridManager.WhyNot(d);
            if (why.Length > 0) { EventBus.RaiseToast(why, "icon_schloss"); return; }
            int x, y;
            Vector2 near = FarmCameraController.Instance != null ? (Vector2)FarmCameraController.Instance.transform.position : Vector2.zero;
            if (!FarmGridManager.FindSpot(d, GameManager.Save.currentZone, near, out x, out y))
            {
                EventBus.RaiseToast("Hier ist kein Platz mehr frei. Räum etwas weg oder leg neue Wildnis frei!", "wild_1");
                IsoGrid.ToCell(near, out x, out y);
            }
            Begin(d, null, x, y, false);
        }

        public void StartMove(PlacedObject o)
        {
            Begin(BuildCatalog.Get(o.id), o, o.gx, o.gy, o.rotated);
            FarmGridManager.Instance.Hide(o.uid);
        }

        private void Begin(BuildDef d, PlacedObject moving, int x, int y, bool rot)
        {
            if (Active) End();
            Active = true;
            Def = d;
            Moving = moving;
            gx = x;
            gy = y;
            rotated = rot;
            if (ghost == null) ghost = New("Vorschau", "", 23000);
            ghost.gameObject.SetActive(true);
            ShowGrid(true);
            Refresh();
            if (FarmCameraController.Instance != null) FarmCameraController.Instance.CenterOn(Center());
            if (BuildModeUI.Instance != null) BuildModeUI.Instance.Show();
        }

        private Vector2 Center()
        {
            int w, h;
            BuildCatalog.Size(Def, rotated, out w, out h);
            return IsoGrid.Center(gx, gy, w, h);
        }

        private void Refresh()
        {
            int w, h;
            BuildCatalog.Size(Def, rotated, out w, out h);
            int zone = GameManager.Save.currentZone;
            int ignore = Moving != null ? Moving.uid : -1;
            Valid = FarmGridManager.CanPlace(Def, zone, gx, gy, rotated, ignore);
            var look = new PlacedObject { id = Def.Id, rotated = rotated, level = Moving != null ? Moving.level : 1, ready = Moving != null ? Moving.ready : 0 };
            ghost.sprite = Art.Get(BuildCatalog.SpriteKey(Def, look));
            Vector2 c = Center();
            ghost.transform.position = new Vector3(c.x, c.y, 0f);
            ghost.color = Valid ? new Color(1f, 1f, 1f, 0.85f) : new Color(1f, 0.72f, 0.7f, 0.7f);
            while (cells.Count < w * h) cells.Add(New("Feld", "fx_feld_ok", 22900));
            for (int i = 0; i < cells.Count; i++)
            {
                bool on = i < w * h;
                cells[i].gameObject.SetActive(on);
                if (!on) continue;
                int x = gx + i % w;
                int y = gy + i / w;
                cells[i].sprite = Art.Get(FarmGridManager.CellFree(zone, x, y, ignore) ? "fx_feld_ok" : "fx_feld_nein");
                Vector2 p = IsoGrid.ToWorld(x, y);
                cells[i].transform.position = new Vector3(p.x, p.y, 0f);
            }
            if (BuildModeUI.Instance != null) BuildModeUI.Instance.Refresh();
        }

        private void ShowGrid(bool on)
        {
            foreach (SpriteRenderer r in grid) r.gameObject.SetActive(false);
            if (!on) return;
            int zone = GameManager.Save.currentZone;
            int n = 0;
            for (int x = IsoGrid.Min; x <= IsoGrid.Max; x++)
            {
                for (int y = IsoGrid.Min; y <= IsoGrid.Max; y++)
                {
                    if (!IsoGrid.InField(zone, x, y) || !ZoneManager.IsParcelFree(zone, IsoGrid.Parcel(x, y))) continue;
                    if (n >= grid.Count) grid.Add(New("Raster", "fx_feld_raster", -19000));
                    Vector2 p = IsoGrid.ToWorld(x, y);
                    grid[n].transform.position = new Vector3(p.x, p.y, 0f);
                    grid[n].gameObject.SetActive(true);
                    n++;
                }
            }
        }

        public void PointerDown(Vector2 w)
        {
            Vector2 c = Center();
            float reach = 0.7f + (Def.W + Def.H) * 0.28f;
            dragging = (w - c).magnitude < reach || ghost.sprite != null && ghost.bounds.Contains(new Vector3(w.x, w.y, ghost.bounds.center.z)) && (w - c).magnitude < 2.2f;
            grab = c - w;
        }

        /// <summary>Gibt false zurück, wenn stattdessen die Kamera geschoben werden soll.</summary>
        public bool PointerDrag(Vector2 w)
        {
            if (!dragging) return false;
            SetCenter(w + grab);
            return true;
        }

        public void PointerUp() { dragging = false; }
        public void Tap(Vector2 w) { SetCenter(w); }

        private void SetCenter(Vector2 center)
        {
            int w, h;
            BuildCatalog.Size(Def, rotated, out w, out h);
            Vector2 g = IsoGrid.ToGrid(center) - new Vector2((w - 1) * 0.5f, (h - 1) * 0.5f);
            int x = Mathf.Clamp(Mathf.RoundToInt(g.x), IsoGrid.Min, IsoGrid.Max);
            int y = Mathf.Clamp(Mathf.RoundToInt(g.y), IsoGrid.Min, IsoGrid.Max);
            if (x == gx && y == gy) return;
            gx = x;
            gy = y;
            Refresh();
        }

        public void Rotate()
        {
            if (!Def.Rotatable) return;
            rotated = !rotated;
            Refresh();
        }

        public void Confirm()
        {
            if (!Active) return;
            if (!Valid) { EventBus.RaiseToast("Hier passt es leider nicht hin. Such ein freies Plätzchen!", "icon_verschieben"); return; }
            Vector2 c = Center();
            if (Moving != null)
            {
                PlacedObject o = Moving;
                FarmGridManager.Instance.Hide(-1);
                FarmGridManager.Move(o, gx, gy, rotated);
                End();
                AudioManager.Play("bauen");
                return;
            }
            PlacedObject placed = FarmGridManager.Place(Def, GameManager.Save.currentZone, gx, gy, rotated);
            if (placed == null) { EventBus.RaiseToast(FarmGridManager.WhyNot(Def), "icon_taler"); return; }
            AudioManager.Play("bauen");
            Haptics.Light();
            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Burst("fx_staub", c, 14, 0.8f);
            // Beete, Wege, Zäune und Bäume baut man gern in Reihe.
            bool again = (Def.Kind == BuildKind.Plot || Def.Kind == BuildKind.Decoration || Def.Kind == BuildKind.Tree) && FarmGridManager.WhyNot(Def).Length == 0;
            int x, y;
            if (again && FarmGridManager.FindSpot(Def, GameManager.Save.currentZone, c, out x, out y))
            {
                int w, h;
                BuildCatalog.Size(Def, rotated, out w, out h);
                // Möglichst in derselben Richtung weiterbauen
                if (FarmGridManager.CanPlace(Def, GameManager.Save.currentZone, gx + w, gy, rotated)) { gx += w; }
                else if (FarmGridManager.CanPlace(Def, GameManager.Save.currentZone, gx, gy + h, rotated)) { gy += h; }
                else { gx = x; gy = y; }
                Refresh();
            }
            else End();
        }

        public void StoreMoving()
        {
            if (Moving == null) return;
            PlacedObject o = Moving;
            FarmGridManager.Instance.Hide(-1);
            if (FarmGridManager.Store(o)) EventBus.RaiseToast(BuildCatalog.Get(o.id).Name + " liegt jetzt im Lager.", "icon_lager");
            End();
        }

        public void SellMoving()
        {
            if (Moving == null) return;
            PlacedObject o = Moving;
            FarmGridManager.Instance.Hide(-1);
            FarmGridManager.Sell(o);
            End();
        }

        public void Cancel()
        {
            if (!Active) return;
            if (Moving != null) FarmGridManager.Instance.Hide(-1);
            End();
        }

        private void End()
        {
            Active = false;
            Moving = null;
            dragging = false;
            if (ghost != null) ghost.gameObject.SetActive(false);
            foreach (SpriteRenderer r in cells) r.gameObject.SetActive(false);
            ShowGrid(false);
            if (BuildModeUI.Instance != null) BuildModeUI.Instance.Hide();
        }
    }
}
