using System.Collections.Generic;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Touch = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace HeikesMaerchenhof
{
    public enum FarmTool { Hand, Saeen, Giessen, Duengen, Ernten, Umbauen }

    /// <summary>
    /// Übersetzt Finger (oder Maus im Editor) in Handlungen: tippen, wischen, schieben, zoomen und bauen.
    /// Jede Berührung wird zuerst gegen die Oberfläche geprüft, damit nichts versehentlich durchrutscht.
    /// </summary>
    public class FarmInteractionController : MonoBehaviour
    {
        public static FarmInteractionController Instance { get; private set; }

        public FarmTool Tool { get; private set; }
        public string SowCrop { get; private set; }
        public string FertilizerItem = "hofmist";

        private bool down, moved, overUi, working, pinching;
        private Vector2 startPos, lastPos;
        private float downTime, lastTap;
        private Vector2 lastTapPos;
        private float pinchDistance;
        private readonly HashSet<int> touched = new HashSet<int>();
        private readonly List<RaycastResult> hits = new List<RaycastResult>();
        private PlotController selected;

        private void Awake()
        {
            Instance = this;
            SowCrop = "walderdbeere";
        }

        private void Start() { if (GameManager.Ready && !string.IsNullOrEmpty(GameManager.Save.lastCrop)) SowCrop = GameManager.Save.lastCrop; }

        private void OnEnable() { EnhancedTouchSupport.Enable(); }
        private void OnDisable() { EnhancedTouchSupport.Disable(); }
        private void OnDestroy() { if (Instance == this) Instance = null; }

        public void SetTool(FarmTool tool, string crop = null)
        {
            Tool = tool;
            if (!string.IsNullOrEmpty(crop)) SowCrop = crop;
            Select(null);
            if (BuildMode.Instance != null && BuildMode.Instance.Active) BuildMode.Instance.Cancel();
            EventBus.RaiseSettings();
        }

        public void Select(PlotController p)
        {
            if (selected != null) selected.SetSelected(false);
            selected = p;
            if (selected != null) selected.SetSelected(true);
        }

        private bool OverUi(Vector2 pos, int pointerId)
        {
            EventSystem es = EventSystem.current;
            if (es == null) return false;
            if (es.IsPointerOverGameObject() || pointerId >= 0 && es.IsPointerOverGameObject(pointerId)) return true;
            hits.Clear();
            es.RaycastAll(new PointerEventData(es) { position = pos }, hits);
            return hits.Count > 0;
        }

        private void Update()
        {
            if (!GameManager.Ready || FarmCameraController.Instance == null) return;
            if (Touch.activeTouches.Count > 0) HandleTouches();
            else HandleMouse();
        }

        private void HandleTouches()
        {
            if (Touch.activeTouches.Count >= 2)
            {
                Touch a = Touch.activeTouches[0];
                Touch b = Touch.activeTouches[1];
                float dist = Vector2.Distance(a.screenPosition, b.screenPosition);
                Vector2 mid = (a.screenPosition + b.screenPosition) * 0.5f;
                if (!pinching) { pinching = true; pinchDistance = dist; lastPos = mid; if (down) Release(true); overUi = OverUi(mid, a.touchId); }
                else if (!overUi)
                {
                    if (dist > 1f) FarmCameraController.Instance.Zoom(pinchDistance / dist, mid);
                    FarmCameraController.Instance.Drag(mid - lastPos);
                }
                pinchDistance = Mathf.Max(1f, dist);
                lastPos = mid;
                return;
            }
            Touch t = Touch.activeTouches[0];
            if (pinching)
            {
                // Nach dem Zoomen erst wieder reagieren, wenn alle Finger oben sind.
                if (t.phase == UnityEngine.InputSystem.TouchPhase.Ended || t.phase == UnityEngine.InputSystem.TouchPhase.Canceled) { pinching = false; FarmCameraController.Instance.EndDrag(); }
                return;
            }
            switch (t.phase)
            {
                case UnityEngine.InputSystem.TouchPhase.Began: Press(t.screenPosition, t.touchId); break;
                case UnityEngine.InputSystem.TouchPhase.Moved:
                case UnityEngine.InputSystem.TouchPhase.Stationary: Hold(t.screenPosition); break;
                case UnityEngine.InputSystem.TouchPhase.Ended: Hold(t.screenPosition); Release(false); break;
                case UnityEngine.InputSystem.TouchPhase.Canceled: Release(true); break;
            }
        }

        private void HandleMouse()
        {
            if (pinching) { pinching = false; FarmCameraController.Instance.EndDrag(); }
            Mouse m = Mouse.current;
            if (m == null) { if (down) Release(true); return; }
            Vector2 pos = m.position.ReadValue();
            if (m.leftButton.wasPressedThisFrame) Press(pos, -1);
            else if (m.leftButton.isPressed) Hold(pos);
            else if (down) Release(false);
            float scroll = m.scroll.ReadValue().y;
            if (Mathf.Abs(scroll) > 0.01f && !OverUi(pos, -1)) FarmCameraController.Instance.Zoom(scroll > 0f ? 0.92f : 1.087f, pos);
        }

        private Vector2 World(Vector2 screen) { return FarmCameraController.Instance.ToWorld(screen); }

        private void Press(Vector2 pos, int id)
        {
            down = true;
            moved = working = false;
            overUi = OverUi(pos, id);
            startPos = lastPos = pos;
            downTime = Time.unscaledTime;
            touched.Clear();
            if (overUi) return;
            FarmCameraController.Instance.Stop();
            if (BuildMode.Instance != null && BuildMode.Instance.Active) { BuildMode.Instance.PointerDown(World(pos)); return; }
            if (Tool != FarmTool.Hand && Tool != FarmTool.Umbauen && PlotAt(World(pos)) != null) { working = true; Work(World(pos)); }
        }

        private void Hold(Vector2 pos)
        {
            if (!down || overUi) return;
            float limit = Screen.height * 0.018f;
            if (!moved && (pos - startPos).magnitude > limit) { moved = true; if (RadialActionMenu.Instance != null) RadialActionMenu.Instance.Hide(); }
            if (BuildMode.Instance != null && BuildMode.Instance.Active)
            {
                if (moved && !BuildMode.Instance.PointerDrag(World(pos))) FarmCameraController.Instance.Drag(pos - lastPos);
                lastPos = pos;
                return;
            }
            // Kurz auf einem reifen Beet bleiben und dann wischen: ernten ohne Werkzeugwechsel
            if (!working && !moved && Tool == FarmTool.Hand && Time.unscaledTime - downTime > 0.2f)
            {
                PlacedObject o = PlotAt(World(pos));
                if (o != null && CropSystem.IsRipe(o)) { working = true; Haptics.Light(); }
            }
            if (working) WorkLine(lastPos, pos);
            else if (moved) FarmCameraController.Instance.Drag(pos - lastPos);
            lastPos = pos;
        }

        private void Release(bool canceled)
        {
            bool tap = down && !overUi && !moved && !working && !canceled;
            down = false;
            FarmCameraController.Instance.EndDrag();
            if (BuildMode.Instance != null && BuildMode.Instance.Active)
            {
                BuildMode.Instance.PointerUp();
                if (tap) BuildMode.Instance.Tap(World(lastPos));
                return;
            }
            if (tap) Tap(lastPos);
        }

        private static PlacedObject PlotAt(Vector2 w)
        {
            int gx, gy;
            IsoGrid.ToCell(w, out gx, out gy);
            PlacedObject o = FarmGridManager.At(GameManager.Save.currentZone, gx, gy);
            return CropSystem.IsPlot(o) ? o : null;
        }

        /// <summary>Auch bei schnellem Wischen kein Feld auslassen.</summary>
        private void WorkLine(Vector2 a, Vector2 b)
        {
            int n = Mathf.Max(1, Mathf.CeilToInt((World(b) - World(a)).magnitude / 0.25f));
            for (int i = 1; i <= n; i++) Work(World(Vector2.Lerp(a, b, i / (float)n)));
        }

        private void Work(Vector2 w)
        {
            PlacedObject o = PlotAt(w);
            if (o == null || !touched.Add(o.uid)) return;
            FarmTool t = Tool == FarmTool.Hand ? FarmTool.Ernten : Tool;
            Do(o, t);
        }

        /// <summary>Schickt Heike zu einem Beet, um etwas zu tun.</summary>
        public void Do(PlacedObject o, FarmTool tool)
        {
            HeikeController h = HeikeController.Instance;
            if (h == null) return;
            switch (tool)
            {
                case FarmTool.Saeen:
                    string crop = SowCrop;
                    if (CropSystem.IsRipe(o)) { Do(o, FarmTool.Ernten); return; }
                    if (CropSystem.IsEmpty(o)) h.Enqueue(o, HeikePose.Sow, () => { if (CropSystem.Sow(o, crop)) Feedback("saat", o, false); });
                    break;
                case FarmTool.Giessen:
                    if (CropSystem.IsGrowing(o) && !o.watered) h.Enqueue(o, HeikePose.Water, () => { if (CropSystem.Water(o)) Feedback("wasser", o, true); });
                    break;
                case FarmTool.Duengen:
                    string item = FertilizerItem;
                    if (!string.IsNullOrEmpty(o.crop))
                    {
                        if (InventoryManager.Count(item) <= 0) { EventBus.RaiseToast("Davon ist gerade nichts mehr da: " + GameDatabase.ItemName(item), "item_" + item); return; }
                        h.Enqueue(o, HeikePose.Sow, () => { if (CropSystem.Fertilize(o, item)) Feedback("glitzer", o, false); });
                    }
                    break;
                case FarmTool.Ernten:
                    if (CropSystem.IsRipe(o)) h.Enqueue(o, HeikePose.Harvest, () => { if (CropSystem.Harvest(o)) Feedback("plopp", o, false); });
                    break;
            }
        }

        private static void Feedback(string sound, PlacedObject o, bool water)
        {
            AudioManager.Play(sound);
            Haptics.Light();
            if (ParticleEffectsManager.Instance == null) return;
            Vector3 p = FarmGridManager.WorldOf(o);
            if (water) ParticleEffectsManager.Instance.Drops(p);
            else if (sound == "glitzer") ParticleEffectsManager.Instance.Burst("fx_funkel", p, 10, 0.5f);
            else if (sound == "plopp") ParticleEffectsManager.Instance.Burst("fx_blatt_gruen", p, 6, 0.4f);
            else ParticleEffectsManager.Instance.Burst("fx_staub", p, 5, 0.3f);
        }

        // ------------------------------------------------------------------ Tippen

        private void Tap(Vector2 screen)
        {
            Vector2 w = World(screen);
            bool doubleTap = Time.unscaledTime - lastTap < 0.32f && (screen - lastTapPos).magnitude < Screen.height * 0.06f;
            lastTap = Time.unscaledTime;
            lastTapPos = screen;
            RadialActionMenu ring = RadialActionMenu.Instance;
            if (ring != null && ring.Visible) ring.Hide();
            Select(null);

            if (Tool != FarmTool.Umbauen && CompanionBird.Instance != null && CompanionBird.Instance.Hit(w)) { CompanionBird.Instance.Tapped(); return; }
            // Wartet an der Stelle etwas zum Einsammeln, geht das vor – auch wenn der Hund gerade dahinter schläft.
            FarmObject v = FarmGridManager.Instance != null ? FarmGridManager.Instance.Pick(w) : null;
            bool waits = v != null && v.Waiting;
            if (!waits && Tool == FarmTool.Hand && PetController.Instance != null && PetController.Instance.TapAt(w)) return;
            if (!waits && Tool == FarmTool.Hand && HelperCrew.Instance != null && HelperCrew.Instance.TapAt(w)) { AudioManager.Play("tipp"); return; }
            if (Tool != FarmTool.Umbauen && VillagerController.Instance != null && VillagerController.Instance.TapAt(w)) { AudioManager.Play("tipp"); return; }

            if (v != null && !(v.Def.Flat && v.Def.Kind == BuildKind.Decoration && Tool != FarmTool.Umbauen)) { TapObject(v); return; }

            string mark = ZoneManager.Instance != null ? ZoneManager.Instance.HitLandmark(w) : null;
            if (mark != null)
            {
                if (HeikeController.Instance != null) HeikeController.Instance.WalkTo(ZoneManager.Instance.LandmarkPosition + new Vector2(0f, -0.7f));
                TapLandmark(mark);
                return;
            }

            if (Tool != FarmTool.Umbauen && FishingSystem.IsWater(w))
            {
                if (HeikeController.Instance != null) HeikeController.Instance.WalkTo(w);
                AngelUI.OpenAt(GameManager.Save.currentZone);
                return;
            }

            int gx, gy;
            IsoGrid.ToCell(w, out gx, out gy);
            int zone = GameManager.Save.currentZone;
            int parcel = IsoGrid.Parcel(gx, gy);
            if (parcel >= 0 && w.y < IsoGrid.Top(zone) && !ZoneManager.IsParcelFree(zone, parcel)) { if (HeikeController.Instance != null) HeikeController.Instance.WalkTo(w); ConfirmPopup.AskParcel(zone, parcel); return; }

            if (doubleTap && HeikeController.Instance != null) { FarmCameraController.Instance.CenterOn((Vector2)HeikeController.Instance.transform.position + new Vector2(0f, 0.6f)); return; }
            if (HeikeController.Instance != null) HeikeController.Instance.WalkTo(w);
        }

        private float nextShow;

        private void TapObject(FarmObject v)
        {
            PlacedObject o = v.Data;
            HeikeController h = HeikeController.Instance;
            AudioManager.Play("tipp");
            if (ForageSystem.IsFind(o))
            {
                System.Action pick = () => { if (ForageSystem.Pick(o)) { AudioManager.Play("plopp"); Haptics.Light(); } };
                if (h != null) h.Enqueue(o, HeikePose.Harvest, pick); else pick();
                return;
            }
            if (Tool == FarmTool.Umbauen)
            {
                if (v.Def.Kind == BuildKind.Obstacle) ConfirmPopup.AskObstacle(o);
                else BuildMode.Instance.StartMove(o);
                return;
            }
            if (h != null && Tool == FarmTool.Hand) h.Approach(o);
            switch (v.Def.Kind)
            {
                case BuildKind.Plot:
                    if (CropSystem.IsRipe(o)) { Do(o, FarmTool.Ernten); return; }
                    if (Tool != FarmTool.Hand) { Do(o, Tool); return; }
                    Select((PlotController)v);
                    if (RadialActionMenu.Instance != null) RadialActionMenu.Instance.ShowFor(o);
                    return;
                case BuildKind.Tree:
                    if (TreeSystem.IsRipe(o)) h.Enqueue(o, HeikePose.Harvest, () => { if (TreeSystem.Harvest(o)) { AudioManager.Play("plopp"); Haptics.Light(); } });
                    else ObjectInfoUI.Instance.OpenFor(o);
                    return;
                case BuildKind.Stable:
                    if (AnimalStable.IsReady(o)) h.Enqueue(o, HeikePose.Harvest, () => { if (AnimalStable.Collect(o)) AudioManager.Play("plopp"); });
                    else ObjectInfoUI.Instance.OpenFor(o);
                    return;
                case BuildKind.Workshop:
                    if (WorkshopSystem.ReadyCount(o) > 0) { WorkshopSystem.Collect(o); AudioManager.Play("plopp"); }
                    else if (o.id == "muehle") MillUI.Instance.OpenFor(o);
                    else WorkshopUI.Instance.OpenFor(o);
                    return;
                case BuildKind.Obstacle: ConfirmPopup.AskObstacle(o); return;
                case BuildKind.Building:
                    if (o.id == "scheune" || o.id == "markt") BarnUI.Instance.OpenFor(o);
                    else if (o.id == "stand") OrdersUI.Instance.Open();
                    else if (o.id == "kompost" && FarmObject.CompostReady(o) > 0) { FarmObject.CollectCompost(o); AudioManager.Play("plopp"); }
                    else if (o.id == "brunnen")
                    {
                        if (!GameManager.Save.repairs.Contains("brunnen")) ConfirmPopup.AskRepair("brunnen");
                        else if (GameManager.Save.water >= CropSystem.TankSize) ObjectInfoUI.Instance.OpenFor(o); // Kanne schon voll: Infokarte mit „Verschieben“
                        else { CropSystem.RefillTank(); AudioManager.Play("wasser"); EventBus.RaiseToast("Deine Gießkanne ist wieder randvoll.", "icon_wasser"); }
                    }
                    else ObjectInfoUI.Instance.OpenFor(o);
                    return;
                default:
                    if (o.id == LuckSystem.Id && LuckSystem.Ready)
                    {
                        System.Action lucky = () =>
                        {
                            if (!LuckSystem.Take(FarmGridManager.WorldOf(o) + new Vector3(0f, 0.7f, 0f))) return;
                            AudioManager.Play("glitzer");
                            Haptics.Light();
                            v.Bounce();
                            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Hearts(FarmGridManager.WorldOf(o) + new Vector3(0f, 0.6f, 0f));
                        };
                        if (h != null) h.Enqueue(o, HeikePose.Pet, lucky); else lucky();
                        return;
                    }
                    if (o.id == "deko_feuerwerkskiste" && Tool == FarmTool.Hand && Time.time > nextShow) { nextShow = Time.time + 6f; NewYearSystem.Show(6); return; }
                    ObjectInfoUI.Instance.OpenFor(o);
                    return;
            }
        }

        private static void TapLandmark(string id)
        {
            if (GameDatabase.Repair(id) != null && !GameManager.Save.repairs.Contains(id)) { ConfirmPopup.AskRepair(id); return; }
            switch (id)
            {
                case "bruecke": ZoneMapUI.Instance.Open(); break;
                case "pilzhaus": if (FriendshipSystem.IsKnown("flora")) FriendsUI.Instance.OpenFor("flora"); break;
                case "bootshaus": if (FriendshipSystem.IsKnown("hinnerk")) FriendsUI.Instance.OpenFor("hinnerk"); break;
                case "sternwarte": if (FriendshipSystem.IsKnown("aurelius")) FriendsUI.Instance.OpenFor("aurelius"); break;
                case "quelle": EventBus.RaiseToast("Die Quelle plätschert fröhlich vor sich hin.", "icon_wasser"); break;
                case "sonnenhaus": EventBus.RaiseToast("In der Feldscheune duftet es nach Stroh und warmem Brot.", "item_weizen"); break;
                case "riesenbaum": EventBus.RaiseToast("Der alte Baum knarrt gemütlich. Drinnen kocht jemand Tee.", "item_waldpilz"); break;
                case "schneehuette": EventBus.RaiseToast("In der Hütte brennt der Kamin, und auf dem Tisch steht heißer Kakao.", "item_kuschelsocken"); break;
                case "apfelhaus": if (FriendshipSystem.IsKnown("mathilde")) FriendsUI.Instance.OpenFor("mathilde"); else EventBus.RaiseToast("Oma Mathilde winkt aus dem Fenster. Sie hat schon wieder Kuchen im Ofen.", "item_apfelmus"); break;
                case "fischerhaus": if (FriendshipSystem.IsKnown("fiete")) FriendsUI.Instance.OpenFor("fiete"); else EventBus.RaiseToast("Links ein neues Dach, rechts ein neues Dach, und drinnen riecht es nach Seife und Meer.", "item_muschel"); break;
                case "feenbaum": if (FriendshipSystem.IsKnown("linnea")) FriendsUI.Instance.OpenFor("linnea"); else EventBus.RaiseToast("Hinter der kleinen Tür kichert jemand.", "item_feenorchidee"); break;
                default: EventBus.RaiseToast("Die alte Obsthütte duftet nach Äpfeln und Sommer.", "item_apfel"); break;
            }
        }
    }

    /// <summary>Sanftes Vibrieren, abschaltbar in den Einstellungen.</summary>
    public static class Haptics
    {
        private static float last;

        public static void Light()
        {
            if (!GameManager.Ready || !GameManager.Save.settings.haptics || Time.unscaledTime - last < 0.06f) return;
            last = Time.unscaledTime;
            Vibrate(14);
        }

        private static void Vibrate(long ms)
        {
#if UNITY_ANDROID && !UNITY_EDITOR
            try
            {
                using (var player = new AndroidJavaClass("com.unity3d.player.UnityPlayer"))
                using (var activity = player.GetStatic<AndroidJavaObject>("currentActivity"))
                using (var vibrator = activity.Call<AndroidJavaObject>("getSystemService", "vibrator"))
                using (var version = new AndroidJavaClass("android.os.Build$VERSION"))
                {
                    if (vibrator == null) return;
                    if (version.GetStatic<int>("SDK_INT") >= 26)
                    {
                        using (var effects = new AndroidJavaClass("android.os.VibrationEffect"))
                        using (var effect = effects.CallStatic<AndroidJavaObject>("createOneShot", ms, 60))
                            vibrator.Call("vibrate", effect);
                    }
                    else vibrator.Call("vibrate", ms);
                }
            }
            catch (System.Exception) { }
#endif
        }
    }
}
