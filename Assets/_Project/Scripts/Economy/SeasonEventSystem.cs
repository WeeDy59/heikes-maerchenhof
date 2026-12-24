using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    /// <summary>Vier Feste im Jahr – automatisch nach Kalender oder in den Einstellungen frei wählbar.</summary>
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
                return all.Find(x => x.months.Contains(month)) ?? all[0];
            }
        }

        public static string CurrentId { get { return Current.id; } }

        public static EventState State
        {
            get
            {
                SaveData s = GameManager.Save;
                SeasonEventData e = Current;
                int year = GameTime.LocalNow.Month == 12 ? GameTime.LocalNow.Year + 1 : GameTime.LocalNow.Year;
                if (s.season.id != e.id || s.season.year != year) s.season = new EventState { id = e.id, year = year };
                while (s.season.progress.Count < e.tasks.Count) s.season.progress.Add(0);
                return s.season;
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
