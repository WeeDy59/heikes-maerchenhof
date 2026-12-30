namespace HeikesMaerchenhof
{
    /// <summary>Erfolge mit je vier Stufen. Belohnt wird mit Sternentalern.</summary>
    public static class AchievementSystem
    {
        public static int Value(AchievementData a)
        {
            SaveData s = GameManager.Save;
            switch (a.goal)
            {
                case "charme": return DecorationSystem.Charm;
                case "diary": return s.diaryPages;
                case "friend": int n = 0; foreach (FriendState f in s.friends) n += f.episodes; return n;
                case "tale": return s.tales.Count;
                case "fishbook": return s.fish.Count;
                case "quest": return QuestManager.FinishedMainQuests;
                default: return GameManager.Counter(a.goal);
            }
        }

        public static int Claimed(string id)
        {
            ItemStack s = GameManager.Save.achievements.Find(x => x.id == id);
            return s == null ? 0 : s.count;
        }

        public static bool CanClaim(AchievementData a) { int c = Claimed(a.id); return c < a.steps.Count && Value(a) >= a.steps[c]; }
        public static bool AnyClaimable { get { return GameDatabase.Achievements.achievements.Exists(CanClaim); } }

        public static bool Claim(AchievementData a)
        {
            if (!CanClaim(a)) return false;
            ItemStack s = GameManager.Save.achievements.Find(x => x.id == a.id);
            if (s == null) { s = new ItemStack { id = a.id }; GameManager.Save.achievements.Add(s); }
            s.count++;
            GameManager.Earn(50 * s.count * s.count, s.count + 1);
            GameManager.SaveSoon();
            return true;
        }
    }
}
