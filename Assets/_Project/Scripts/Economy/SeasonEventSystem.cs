using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    /// <summary>Die Feste im Jahr – automatisch nach Kalender oder in den Einstellungen frei wählbar.</summary>
    public static class SeasonEventSystem
    {
        public static SeasonEventData Current
        {
            get
            {
                string pick = GameManager.Save.settings.season;
                List<SeasonEventData> all = GameDatabase.Events.events;
                SeasonEventData e = all.Find(x => x.id == pick);
                if (e != null) return e;
                int month = GameTime.LocalNow.Month;
                int today = month * 100 + GameTime.LocalNow.Day;
                e = all.Find(x => x.from > 0 && (x.from <= x.to ? today >= x.from && today <= x.to : today >= x.from || today <= x.to));
                if (e != null) return e;
                return all.Find(x => x.months.Contains(month)) ?? all[0];
            }
        }

        public static string CurrentId { get { return Current.id; } }

        public static bool Snow { get { return Current.effect == "schnee" || Current.effect == "feuerwerk"; } }
        public static bool NewYear { get { return CurrentId == "neujahr"; } }

        /// <summary>Jedes Fest merkt sich seinen eigenen Stand, auch wenn zwischendurch ein anderes gefeiert wird.</summary>
        public static EventState State
        {
            get
            {
                SaveData s = GameManager.Save;
                SeasonEventData e = Current;
                int year = GameTime.LocalNow.Month == 12 ? GameTime.LocalNow.Year + 1 : GameTime.LocalNow.Year;
                if (!string.IsNullOrEmpty(s.season.id))
                {
                    // Stand aus einer älteren Spielversion übernehmen
                    if (!s.seasons.Exists(x => x.id == s.season.id && x.year == s.season.year)) s.seasons.Add(s.season);
                    s.season = new EventState();
                }
                EventState st = s.seasons.Find(x => x.id == e.id && x.year == year);
                if (st == null)
                {
                    st = new EventState { id = e.id, year = year };
                    s.seasons.RemoveAll(x => x.year < year - 1);
                    s.seasons.Add(st);
                    foreach (EventTask t in e.tasks) if (t.goal.type == "clear") FarmGridManager.EnsureObstacles(t.goal.amount);
                }
                while (st.progress.Count < e.tasks.Count) st.progress.Add(0);
                return st;
            }
        }

        public static void OnProgress(string type, string target, int amount)
        {
            SeasonEventData e = Current;
            EventState st = State;
            for (int i = 0; i < e.tasks.Count; i++)
            {
                if (st.claimed.Contains(i) || !QuestManager.Matches(e.tasks[i].goal, type, target)) continue;
                int before = st.progress[i];
                st.progress[i] = System.Math.Min(e.tasks[i].goal.amount, before + amount);
                if (before < e.tasks[i].goal.amount && st.progress[i] >= e.tasks[i].goal.amount)
                    EventBus.RaiseToast("Festaufgabe geschafft: " + e.tasks[i].title + "!", "icon_fest");
            }
        }

        public static bool Unlocked(EventTask t) { return QuestManager.GoalUnlocked(t.goal); }

        public static bool Claim(int i)
        {
            EventState st = State;
            EventTask t = Current.tasks[i];
            if (st.claimed.Contains(i) || st.progress[i] < t.goal.amount) return false;
            st.claimed.Add(i);
            int lv = GameManager.Save.level;
            GameManager.Earn(60 + 30 * lv, t.stars);
            LevelSystem.AddEp(LevelSystem.Needed(lv) / 10);
            if (st.claimed.Count == Current.tasks.Count) { GameManager.Earn(0, 5); InventoryManager.Add("zaubergiesskanne", 3); EventBus.RaiseToast("Alle Festaufgaben geschafft! 5 Sternentaler für dich!", "icon_fest"); }
            GameManager.SaveSoon();
            return true;
        }
    }
}
