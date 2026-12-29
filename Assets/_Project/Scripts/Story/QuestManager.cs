using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Zählt mit: Hauptgeschichte, kleine Gefallen der Nachbarn und Tagesaufgaben.</summary>
    public static class QuestManager
    {
        private static bool listening;

        public static void Listen()
        {
            if (listening) return;
            listening = true;
            EventBus.Progress += OnProgress;
        }

        // ------------------------------------------------------------------ Ziele

        public static bool Matches(GoalData g, string type, string target)
        {
            if (g.type != type) return false;
            if (string.IsNullOrEmpty(g.target)) return true;
            return g.target == "deko" ? target.StartsWith("deko_") : g.target == target;
        }

        /// <summary>Ziele, die einen Zustand beschreiben, zählen auch, wenn sie schon vorher erfüllt waren. −1 = wird mitgezählt.</summary>
        public static int StateValue(GoalData g)
        {
            SaveData s = GameManager.Save;
            switch (g.type)
            {
                case "level": return s.level;
                case "charme": return DecorationSystem.Charm;
                case "land": return ZoneManager.ClearedParcels;
                case "zone": return ZoneManager.IsOpen(g.amount) ? g.amount : 0;
                case "repair": return s.repairs.Contains(g.target) ? 1 : 0;
                case "upgrade":
                    int best = 0;
                    foreach (PlacedObject o in s.objects) if (o.id == g.target) best = Mathf.Max(best, o.level);
                    return best;
                case "build":
                    int n = 0;
                    foreach (PlacedObject o in s.objects) if (Matches(g, "build", o.id)) n++;
                    foreach (ItemStack i in s.storage) if (Matches(g, "build", i.id)) n += i.count;
                    return n;
                default: return -1;
            }
        }

        public static string Describe(GoalData g)
        {
            string t = g.target ?? "";
            string one = GameDatabase.ItemName(t, g.amount);
            bool any = t.Length == 0;
            switch (g.type)
            {
                case "plant": return any ? "Beete bepflanzen" : "Säen: " + GameDatabase.ItemName(t, 2);
                case "water": return "Pflanzen gießen";
                case "harvest": return any ? "Feldfrüchte ernten" : "Ernten: " + one;
                case "clear": return "Hindernisse wegräumen";
                case "land": return "Wildnis freilegen";
                case "level": return "Level " + g.amount + " erreichen";
                case "charme": return "Hof-Charme sammeln";
                case "sell": return "Waren verkaufen";
                case "order": return "Bestellungen am Verkaufsstand erfüllen";
                case "pet": return "Tiere streicheln";
                case "fish": return any ? "Fische angeln" : "Angeln: " + one;
                case "helper": return "Helfer mit anpacken lassen";
                case "feed": return any ? "Tiere füttern" : "Füttern: " + GameDatabase.Animal(t).stable;
                case "collect": return any ? "Früchte oder Tierprodukte sammeln" : "Sammeln: " + one;
                case "craft": return any ? "In Mühle oder Werkstuben herstellen" : "Herstellen: " + one;
                case "zone": return "Neues Gebiet: " + GameDatabase.Zone(g.amount).name;
                case "repair": return "Reparieren: " + GameDatabase.Repair(t).name;
                case "upgrade": return "Ausbauen: " + (t == "haus" ? GameDatabase.Buildings.upgrades.Find(u => u.stage == g.amount).name : BuildCatalog.Get(t).Name);
                case "build": return t == "deko" ? "Dekorationen aufstellen" : "Bauen: " + BuildCatalog.Get(t).Name;
                default: return "Aufgabe";
            }
        }

        public static string GoalIcon(GoalData g)
        {
            string t = g.target ?? "";
            switch (g.type)
            {
                case "plant": return t.Length > 0 ? "item_" + t : "icon_saat";
                case "harvest": case "collect": case "craft": return t.Length > 0 ? "item_" + t : "icon_ernte";
                case "water": return "icon_wasser";
                case "clear": return "obst_unkraut";
                case "land": return "wild_1";
                case "level": return "icon_ep";
                case "charme": return "icon_charme";
                case "sell": return "icon_taler";
                case "order": return "bld_stand";
                case "pet": return "icon_herz";
                case "fish": return t.Length > 0 ? "item_" + t : "item_bachforelle";
                case "helper": return "item_helfer";
                case "feed": return "icon_futter";
                case "zone": return "icon_karte";
                case "repair": return "icon_bauen";
                case "upgrade": return t == "haus" ? "icon_haus" : "icon_bauen";
                case "build": return t == "deko" ? "deco_blumenbeet" : BuildCatalog.SpriteKey(BuildCatalog.Get(t));
                default: return "icon_quest";
            }
        }

        /// <summary>Ist ein Ziel mit dem jetzigen Fortschritt überhaupt schon machbar?</summary>
        public static bool GoalUnlocked(GoalData g)
        {
            int lv = GameManager.Save.level;
            if (string.IsNullOrEmpty(g.target))
            {
                switch (g.type)
                {
                    case "order": return Has("stand");
                    case "fish": return FishingSystem.Unlocked;
                    case "pet": case "feed": return GameManager.Save.objects.Exists(o => o.id.StartsWith("stall_"));
                    case "craft": return Has("muehle");
                    case "collect": return GameManager.Save.objects.Exists(o => o.id.StartsWith("stall_") || o.id.StartsWith("baum_"));
                    default: return true;
                }
            }
            if (g.type == "build") { BuildDef d = BuildCatalog.Get(g.target); return d == null || d.Level <= lv; }
            return Producible(g.target);
        }

        private static bool Has(string id) { return GameManager.Save.objects.Exists(o => o.id == id); }

        /// <summary>Kann der Hof diese Ware zurzeit selbst herstellen?</summary>
        public static bool Producible(string item)
        {
            ItemData d = GameDatabase.Item(item);
            if (d == null || d.level > GameManager.Save.level) return false;
            CropData c = GameDatabase.Crop(item);
            if (c != null) return !c.storyOnly;
            if (d.category == "fisch") return FishingSystem.Known(item);
            foreach (TreeData t in GameDatabase.Trees.trees) if (t.fruit == item) return Has("baum_" + t.id);
            foreach (AnimalData a in GameDatabase.Animals.animals) if (a.product == item) return Has("stall_" + a.id) && Has("muehle");
            RecipeData r = GameDatabase.Recipe(item);
            if (r == null || !Has(r.workshop)) return false;
            foreach (Ingredient i in r.ingredients) if (!Producible(i.item)) return false;
            return true;
        }

        // ------------------------------------------------------------------ Hauptgeschichte

        public static ChapterData Chapter
        {
            get
            {
                int n = GameManager.Save.chapter;
                return n >= 1 && n <= GameDatabase.Story.chapters.Count ? GameDatabase.Story.chapters[n - 1] : null;
            }
        }

        public static QuestData Main
        {
            get
            {
                ChapterData c = Chapter;
                int i = GameManager.Save.questIndex;
                return c != null && i >= 0 && i < c.quests.Count ? c.quests[i] : null;
            }
        }

        public static int FinishedMainQuests
        {
            get
            {
                int n = 0;
                for (int i = 0; i < GameManager.Save.chapter - 1 && i < GameDatabase.Story.chapters.Count; i++) n += GameDatabase.Story.chapters[i].quests.Count;
                return n + Mathf.Max(0, GameManager.Save.questIndex);
            }
        }

        public static void Begin(QuestData q)
        {
            var p = new QuestProgress { id = q.id };
            for (int i = 0; i < q.goals.Count; i++) p.values.Add(0);
            GameManager.Save.quest = p;
            foreach (GoalData g in q.goals) if (g.type == "clear") FarmGridManager.EnsureObstacles(g.amount + 1);
            EventBus.RaiseQuests();
        }

        public static int Value(QuestData q, int goal)
        {
            GoalData g = q.goals[goal];
            int v = StateValue(g);
            if (v < 0)
            {
                QuestProgress p = GameManager.Save.quest;
                v = p.id == q.id && goal < p.values.Count ? p.values[goal] : 0;
            }
            return Mathf.Clamp(v, 0, g.amount);
        }

        public static bool IsDone(QuestData q)
        {
            for (int i = 0; i < q.goals.Count; i++) if (Value(q, i) < q.goals[i].amount) return false;
            return true;
        }

        private static void OnProgress(string type, string target, int amount)
        {
            SaveData s = GameManager.Save;
            QuestData q = Main;
            if (q != null && s.quest.id == q.id)
                for (int i = 0; i < q.goals.Count && i < s.quest.values.Count; i++)
                    if (Matches(q.goals[i], type, target)) s.quest.values[i] += amount;
            foreach (SideQuestState k in s.sideQuests)
            {
                if (k.finished || !Matches(k.goal, type, target)) continue;
                k.progress = Mathf.Min(k.goal.amount, k.progress + amount);
                if (k.progress >= k.goal.amount) { k.finished = true; EventBus.RaiseToast("Geschafft: " + k.title + "! " + GameDatabase.SpeakerName(k.giver) + " freut sich auf dich.", "icon_haken"); }
            }
            foreach (DailyTaskState d in s.daily)
            {
                if (d.claimed || d.progress >= d.goal.amount || !Matches(d.goal, type, target)) continue;
                d.progress = Mathf.Min(d.goal.amount, d.progress + amount);
                if (d.progress >= d.goal.amount) EventBus.RaiseToast("Tagesaufgabe geschafft! Hol dir im Questbuch deine Belohnung ab.", "icon_haken");
            }
            SeasonEventSystem.OnProgress(type, target, amount);
            EventBus.RaiseQuests();
        }

        // ------------------------------------------------------------------ Nebenaufgaben

        public static void Tick()
        {
            SaveData s = GameManager.Save;
            if (s.dailyDay != GameTime.Today) NewDailies();
            if (s.chapter < 2) return;
            long now = GameTime.Now;
            if (s.nextSideQuest == 0) s.nextSideQuest = now + 60;
            if (s.sideQuests.Count >= 3 || now < s.nextSideQuest) return;
            s.nextSideQuest = now + 720;
            SideQuestState q = NewSideQuest();
            if (q == null) return;
            s.sideQuests.Add(q);
            EventBus.RaiseToast(GameDatabase.SpeakerName(q.giver) + " hat eine Bitte an dich.", "portrait_" + q.giver + "_neugierig");
            EventBus.RaiseQuests();
        }

        private static SideQuestState NewSideQuest()
        {
            SaveData s = GameManager.Save;
            var pool = GameDatabase.SideQuests.sideQuests.FindAll(t => (t.giver == "puenktchen" || FriendshipSystem.IsKnown(t.giver)) && !s.sideQuests.Exists(x => x.giver == t.giver || x.goal.type == t.type));
            for (int k = 0; k < 12 && pool.Count > 0; k++)
            {
                SideQuestTemplate t = pool[Random.Range(0, pool.Count)];
                GoalData g = MakeGoal(t.type, 1f);
                if (g == null) continue;
                return new SideQuestState { giver = t.giver, title = t.title, start = t.start, done = t.done, goal = g, taler = RewardTaler(g, 1.5f), ep = Mathf.Max(8, LevelSystem.Needed(s.level) / 16) };
            }
            return null;
        }

        private static int RewardTaler(GoalData g, float factor)
        {
            ItemData d = GameDatabase.Item(g.target);
            float worth = d != null ? d.price * g.amount * 0.5f : 0f;
            return Mathf.RoundToInt((20f + 9f * Mathf.Pow(GameManager.Save.level, 1.25f) + worth) * factor);
        }

        private static GoalData MakeGoal(string type, float size)
        {
            int lv = GameManager.Save.level;
            var g = new GoalData { type = type, target = "" };
            if (!GoalUnlocked(g)) return null;
            float grow = 1f + Mathf.Min(lv, 40) * 0.05f;
            switch (type)
            {
                case "harvest":
                {
                    var c = GameDatabase.Crops.crops.FindAll(x => x.level <= lv && x.level >= Mathf.Min(lv, 80) / 4 && !x.storyOnly);
                    CropData pick = c[Random.Range(0, c.Count)];
                    g.target = pick.id;
                    g.amount = Mathf.Max(4, Mathf.RoundToInt((pick.seconds < 600 ? 14 : pick.seconds < 3600 ? 10 : 6) * grow * size));
                    return g;
                }
                case "craft":
                {
                    var r = GameDatabase.Workshops.recipes.FindAll(x => x.level <= lv && Producible(x.id));
                    if (r.Count == 0) return null;
                    RecipeData pick = r[Random.Range(0, r.Count)];
                    g.target = pick.id;
                    g.amount = pick.workshop == "muehle" ? 6 : pick.seconds > 1500 ? 1 : 2;
                    return g;
                }
                case "collect":
                {
                    var i = GameDatabase.Items.items.FindAll(x => (x.category == "obst" || x.category == "tier") && Producible(x.id));
                    if (i.Count == 0) return null;
                    g.target = i[Random.Range(0, i.Count)].id;
                    g.amount = Mathf.RoundToInt(4 * size) + 2;
                    return g;
                }
                case "water": g.amount = Mathf.RoundToInt(10 * grow * size); return g;
                case "feed": g.amount = Mathf.RoundToInt(3 * size) + 1; return g;
                case "fish": g.amount = Mathf.RoundToInt(4 * size); return g;
                case "pet": g.amount = Mathf.RoundToInt(5 * size); return g;
                case "sell": g.amount = Mathf.RoundToInt(16 * grow * size); return g;
                case "order": g.amount = Mathf.RoundToInt(3 * size); return g;
                case "clear": g.amount = 3; FarmGridManager.EnsureObstacles(4); return g;
                default: return null;
            }
        }

        public static bool ClaimSide(SideQuestState q)
        {
            if (!q.finished || !GameManager.Save.sideQuests.Remove(q)) return false;
            GameManager.Earn(q.taler);
            LevelSystem.AddEp(q.ep);
            if (q.giver != "puenktchen") FriendshipSystem.AddHeart(q.giver);
            GameManager.Count("side", 1);
            EventBus.RaiseQuests();
            GameManager.SaveSoon();
            return true;
        }

        private static void NewDailies()
        {
            SaveData s = GameManager.Save;
            s.dailyDay = GameTime.Today;
            s.daily.Clear();
            var pool = new List<DailyTemplate>(GameDatabase.SideQuests.daily);
            for (int k = 0; k < 40 && s.daily.Count < 3 && pool.Count > 0; k++)
            {
                DailyTemplate t = pool[Random.Range(0, pool.Count)];
                pool.Remove(t);
                GoalData g = MakeGoal(t.type, 1.3f);
                if (g == null) continue;
                if (t.type != "harvest") g.target = "";
                string name = t.type == "harvest" ? GameDatabase.ItemName(g.target, 2) : "";
                s.daily.Add(new DailyTaskState { goal = g, text = string.Format(t.text, g.amount, name), taler = RewardTaler(g, 1.2f), ep = Mathf.Max(8, LevelSystem.Needed(s.level) / 18) });
            }
            EventBus.RaiseQuests();
        }

        public static bool ClaimDaily(DailyTaskState d)
        {
            if (d.claimed || d.progress < d.goal.amount) return false;
            d.claimed = true;
            GameManager.Earn(d.taler);
            LevelSystem.AddEp(d.ep);
            if (!GameManager.Save.daily.Exists(x => !x.claimed)) { GameManager.Earn(0, 1); EventBus.RaiseToast("Alle Tagesaufgaben geschafft! Ein Sternentaler extra für dich.", "icon_stern"); }
            EventBus.RaiseQuests();
            GameManager.SaveSoon();
            return true;
        }

        public static bool AnyClaimable
        {
            get
            {
                SaveData s = GameManager.Save;
                return s.sideQuests.Exists(x => x.finished) || s.daily.Exists(d => !d.claimed && d.progress >= d.goal.amount);
            }
        }
    }
}
