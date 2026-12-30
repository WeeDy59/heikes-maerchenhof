using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Herz des Spiels: hält den Spielstand, startet ihn, speichert ihn und kennt Geldbeutel und Zähler.</summary>
    public class GameManager : MonoBehaviour
    {
        public static GameManager Instance { get; private set; }
        public static SaveData Save { get; private set; }
        public static bool Ready { get { return Save != null; } }

        public static long LastVisit { get; private set; }
        private float autosave = 30f;
        private float saveSoon = -1f;

        private void Awake()
        {
            if (Instance != null && Instance != this) { Destroy(gameObject); return; }
            Instance = this;
            DontDestroyOnLoad(gameObject);
            GameDatabase.EnsureLoaded();
            EnsureSave();
            ApplyPerformance();
        }

        /// <summary>Lädt den Spielstand oder beginnt ein neues Abenteuer.</summary>
        public static void EnsureSave()
        {
            if (Save != null) return;
            GameDatabase.EnsureLoaded();
            Save = SaveManager.Read() ?? NewGame.Create();
            LastVisit = Save.lastSaved > 0 ? Save.lastSaved : GameTime.Now;
            NewGame.Repair(Save);
        }

        public static void ReplaceSave(SaveData data)
        {
            Save = data;
            NewGame.Repair(Save);
            LastVisit = Save.lastSaved > 0 ? Save.lastSaved : GameTime.Now;
            SaveManager.Write(Save);
        }

        public static void MarkVisitHandled() { LastVisit = GameTime.Now; }

        public static void ApplyPerformance()
        {
            QualitySettings.vSyncCount = 0;
            Application.targetFrameRate = Save != null && Save.settings.batterySaver ? 30 : 60;
            Screen.sleepTimeout = SleepTimeout.SystemSetting;
        }

        private void Update()
        {
            if (Instance != this) return;
            autosave -= Time.unscaledDeltaTime;
            if (saveSoon > 0f) saveSoon -= Time.unscaledDeltaTime;
            if (autosave <= 0f || (saveSoon <= 0f && saveSoon > -1f)) Store(true);
        }

        /// <summary>Nach wichtigen Handlungen: kurz gebündelt speichern, damit nichts verloren geht.</summary>
        public static void SaveSoon()
        {
            if (Instance != null && Instance.saveSoon <= 0f) Instance.saveSoon = 1.2f;
        }

        public void SaveNow() { Store(false); }

        private void Store(bool background)
        {
            autosave = 30f;
            saveSoon = -1f;
            if (Save == null) return;
            if (HeikeController.Instance != null)
            {
                Vector3 p = HeikeController.Instance.transform.position;
                Save.heikeX = p.x;
                Save.heikeY = p.y;
            }
            if (background) SaveManager.WriteInBackground(Save);
            else SaveManager.Write(Save);
        }

        private void OnApplicationPause(bool paused)
        {
            if (paused) SaveNow();
            else if (Save != null)
            {
                LastVisit = Save.lastSaved;
                if (WelcomeBackPopup.Instance != null) WelcomeBackPopup.Instance.CheckReturn();
            }
        }

        private void OnApplicationQuit() { SaveNow(); }

        // ------------------------------------------------------------------ Geldbeutel

        public static bool CanPay(int taler, int stars = 0) { return Save.taler >= taler && Save.stars >= stars; }

        public static bool Pay(int taler, int stars = 0)
        {
            if (!CanPay(taler, stars)) return false;
            Save.taler -= taler;
            Save.stars -= stars;
            EventBus.RaiseWallet();
            return true;
        }

        public static void Earn(int taler, int stars = 0)
        {
            Save.taler += taler;
            Save.stars += stars;
            EventBus.RaiseWallet();
        }

        // ------------------------------------------------------------------ Zähler für Erfolge

        public static int Counter(string id)
        {
            ItemStack s = Save.counters.Find(c => c.id == id);
            return s == null ? 0 : s.count;
        }

        public static void Count(string id, int amount)
        {
            ItemStack s = Save.counters.Find(c => c.id == id);
            if (s == null) { s = new ItemStack { id = id }; Save.counters.Add(s); }
            s.count += amount;
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }
    }

    /// <summary>Der erste Tag im Erdbeertal: ein Häuschen, ein kaputter Brunnen, vier Beete und sehr viel Wildnis.</summary>
    public static class NewGame
    {
        public static SaveData Create()
        {
            var s = new SaveData { created = GameTime.Now, lastSaved = GameTime.Now };
            s.zones.Add(new ZoneState { id = 1, open = true, freeParcels = new List<int> { 5, 6, 9 } });
            Place(s, "haus", -5, -1);
            Place(s, "brunnen", 2, 1);
            Place(s, "plot_1x1", 2, -3);
            Place(s, "plot_1x1", 3, -3);
            Place(s, "plot_1x1", 2, -4);
            Place(s, "plot_1x1", 3, -4);
            string[] ids = { "obst_unkraut", "obst_stein", "obst_unkraut", "obst_stumpf", "obst_unkraut", "obst_stein", "obst_unkraut" };
            int[] xs = { -1, 0, 5, 1, 4, 5, 0 };
            int[] ys = { -4, -6, -2, -2, 0, -5, 0 };
            for (int i = 0; i < ids.Length; i++) if (Free(s, xs[i], ys[i])) Place(s, ids[i], xs[i], ys[i]);
            Vector2 p = IsoGrid.ToWorld(1, -2);
            s.heikeX = p.x;
            s.heikeY = p.y;
            s.inventory.Add(new ItemStack { id = "feenduenger", count = 2 });
            Repair(s);
            return s;
        }

        private static bool Free(SaveData s, int x, int y)
        {
            foreach (PlacedObject o in s.objects)
            {
                int w, h;
                BuildCatalog.Size(BuildCatalog.Get(o.id), o.rotated, out w, out h);
                if (x >= o.gx && x < o.gx + w && y >= o.gy && y < o.gy + h) return false;
            }
            return true;
        }

        private static void Place(SaveData s, string id, int gx, int gy)
        {
            s.objects.Add(new PlacedObject { uid = s.nextUid++, id = id, zone = 1, gx = gx, gy = gy });
        }

        /// <summary>Ergänzt fehlende Einträge (zum Beispiel nach einem Update) und entfernt Unbekanntes.</summary>
        public static void Repair(SaveData s)
        {
            foreach (ZoneData z in GameDatabase.Zones.zones)
                if (s.zones.Find(x => x.id == z.id) == null) s.zones.Add(new ZoneState { id = z.id });
            foreach (FriendData f in GameDatabase.Friends.friends)
                if (s.friends.Find(x => x.id == f.id) == null) s.friends.Add(new FriendState { id = f.id });
            s.objects.RemoveAll(o => o == null || BuildCatalog.Get(o.id) == null);
            foreach (PlacedObject o in s.objects)
            {
                if (o.crop == null) o.crop = "";
                if (o.lastCrop == null) o.lastCrop = "";
                if (o.jobs == null) o.jobs = new List<CraftJob>();
            }
            if (s.helpers == null) s.helpers = new List<HelperState>();
            if (s.pets == null) s.pets = new List<PetState>();
            if (s.fish == null) s.fish = new List<FishState>();
            if (s.helperCrop == null) s.helperCrop = "";
            s.helpers.RemoveAll(h => h == null || GameDatabase.Helper(h.id) == null);
            s.pets.RemoveAll(p => p == null || GameDatabase.Pet(p.id) == null);
            s.fish.RemoveAll(f => f == null || GameDatabase.FishKind(f.id) == null);
            if (s.quest == null) s.quest = new QuestProgress();
            if (s.season == null) s.season = new EventState();
            if (s.seasons == null) s.seasons = new List<EventState>();
            if (s.settings == null) s.settings = new SettingsData();
            if (s.letters == null) s.letters = new List<string>();
            if (s.tales == null) s.tales = new List<string>();
            if (s.days == null) s.days = new List<string>();
            if (s.adventDoors == null) s.adventDoors = new List<int>();
            if (s.adventShown == null) s.adventShown = "";
            s.level = Mathf.Max(1, s.level);
            s.taler = Mathf.Max(0, s.taler);
        }
    }
}
