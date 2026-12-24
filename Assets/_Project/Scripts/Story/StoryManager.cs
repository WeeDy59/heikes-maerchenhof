using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Erzählt „Das Geheimnis des Erdbeertals“: 20 Kapitel, 120 Aufgaben, dazu Tagebuchseiten und Freundschaften.</summary>
    public class StoryManager : MonoBehaviour
    {
        public static StoryManager Instance { get; private set; }

        /// <summary>Zeigt Belohnungen nach Aufgaben oder Kapiteln an (Titel, Text, Taler, Sternentaler, Erfahrung).</summary>
        public static Action<string, string, int, int, int> RewardPresenter;

        private float tick = 1f;

        private void Awake()
        {
            Instance = this;
            QuestManager.Listen();
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        private void Update()
        {
            tick -= Time.deltaTime;
            if (tick > 0f || !GameManager.Ready) return;
            tick = 0.6f;
            DecorationSystem.Tick();
            QuestManager.Tick();
            CustomerOrderSystem.Tick();
            if (!UIWindow.AnyOpen && !DialogueSystem.Busy && GameManager.Save.letterRead) Advance();
        }

        /// <summary>Ein Schritt in der Geschichte, sofern einer ansteht.</summary>
        public static bool Advance()
        {
            SaveData s = GameManager.Save;
            ChapterData c = QuestManager.Chapter;
            if (c == null) return false;
            if (s.questIndex < 0)
            {
                if (s.level < c.level) return false;
                DialogueSystem.Play("Kapitel " + c.number + ": " + c.title, c.intro, () => StartQuest(c, 0));
                return true;
            }
            QuestData q = QuestManager.Main;
            if (q == null) { FinishChapter(c); return true; }
            if (s.quest.id != q.id) { QuestManager.Begin(q); return true; }
            if (!QuestManager.IsDone(q)) return false;
            DialogueSystem.Play(q.title, q.done, () => FinishQuest(c, q));
            return true;
        }

        private static void StartQuest(ChapterData c, int index)
        {
            GameManager.Save.questIndex = index;
            QuestData q = c.quests[index];
            QuestManager.Begin(q);
            GameManager.SaveSoon();
            DialogueSystem.Play(q.title, q.start, () => EventBus.RaiseToast("Neue Aufgabe: " + q.title, "icon_quest"));
        }

        private static void FinishQuest(ChapterData c, QuestData q)
        {
            SaveData s = GameManager.Save;
            if (s.quest.id != q.id) return;
            GameManager.Earn(q.taler, q.stars);
            s.questIndex++;
            s.quest = new QuestProgress();
            LevelSystem.AddEp(q.ep);
            if (RewardPresenter != null) RewardPresenter("Aufgabe geschafft!", q.title, q.taler, q.stars, q.ep);
            EventBus.RaiseQuests();
            GameManager.SaveSoon();
            if (s.questIndex < c.quests.Count) StartQuest(c, s.questIndex);
        }

        private static void FinishChapter(ChapterData c)
        {
            DialogueSystem.Play(c.title, c.outro, () =>
            {
                SaveData s = GameManager.Save;
                if (s.chapter != c.number) return;
                s.chapter++;
                s.questIndex = -1;
                s.quest = new QuestProgress();
                GameManager.Earn(c.rewardTaler, c.rewardStars);
                string extra = "";
                if (c.number == 10) extra = "\nDu bist jetzt die Meisterin des Erdbeertals!";
                if (c.number == 20) extra = "\nDu bist jetzt die Hüterin des Sternensees! Dein Hof lebt für immer weiter.";
                if (RewardPresenter != null) RewardPresenter("Kapitel " + c.number + " geschafft!", "„" + c.title + "“" + extra, c.rewardTaler, c.rewardStars, 0);
                EventBus.RaiseQuests();
                GameManager.SaveSoon();
            });
        }

        /// <summary>Wird ein Ding gerade von der Hauptaufgabe gebraucht?</summary>
        public static bool CurrentGoalTargets(string id)
        {
            QuestData q = QuestManager.Main;
            return q != null && q.goals.Exists(g => g.target == id);
        }

        // ------------------------------------------------------------------ Tagebuch

        /// <summary>Beim Aufräumen und Freilegen tauchen nach und nach Rosalies Tagebuchseiten auf.</summary>
        public static void Found(int amount)
        {
            SaveData s = GameManager.Save;
            s.findings += amount;
            List<DiaryPage> pages = GameDatabase.Diary.pages;
            while (s.diaryPages < pages.Count && s.findings >= 4 + s.diaryPages * 5)
            {
                s.diaryPages++;
                EventBus.RaiseToast("Du hast eine Seite aus Rosalies Tagebuch gefunden: „" + pages[s.diaryPages - 1].title + "“", "item_tagebuch");
                GameManager.Earn(0, s.diaryPages % 4 == 0 ? 2 : 0);
            }
        }
    }

    /// <summary>Freundschaft mit den Bewohnern: Geschenke, Gefallen und je vier kleine Geschichten.</summary>
    public static class FriendshipSystem
    {
        public static readonly int[] Steps = { 2, 5, 9, 14 };

        public static FriendState State(string id) { return GameManager.Save.friends.Find(f => f.id == id); }

        public static bool IsKnown(string id)
        {
            FriendData f = GameDatabase.Friend(id);
            if (f == null) return false;
            SaveData s = GameManager.Save;
            return s.chapter > f.chapter || s.chapter == f.chapter && s.questIndex >= (id == "fridolin" ? 6 : id == "jonas" ? 5 : 1);
        }

        public static bool CanGift(string id) { return IsKnown(id) && State(id).lastGiftDay != GameTime.Today; }

        public static bool Gift(string id, string item)
        {
            FriendData f = GameDatabase.Friend(id);
            if (!CanGift(id) || !f.gifts.Contains(item) || !InventoryManager.Remove(item, 1)) return false;
            State(id).lastGiftDay = GameTime.Today;
            AddHeart(id);
            LevelSystem.AddEp(Mathf.Max(5, LevelSystem.Needed(GameManager.Save.level) / 40));
            GameManager.SaveSoon();
            return true;
        }

        public static void AddHeart(string id)
        {
            FriendState s = State(id);
            if (s == null) return;
            s.hearts++;
            EventBus.RaiseToast(GameDatabase.SpeakerName(id) + " hat dich noch ein bisschen lieber.", "icon_herz");
            if (EpisodeReady(id)) EventBus.RaiseToast(GameDatabase.SpeakerName(id) + " möchte dir etwas erzählen!", "portrait_" + id + "_froehlich");
        }

        public static bool EpisodeReady(string id)
        {
            FriendState s = State(id);
            return s != null && s.episodes < Steps.Length && s.hearts >= Steps[s.episodes];
        }

        public static void PlayEpisode(string id, Action done)
        {
            if (!EpisodeReady(id)) return;
            FriendState s = State(id);
            EpisodeData e = GameDatabase.Friend(id).episodes[s.episodes];
            DialogueSystem.Play(e.title, e.lines, () =>
            {
                s.episodes++;
                GameManager.Earn(0, 1 + s.episodes);
                LevelSystem.AddEp(LevelSystem.Needed(GameManager.Save.level) / 12);
                if (StoryManager.RewardPresenter != null) StoryManager.RewardPresenter("Freundschaft", "„" + e.title + "“", 0, 1 + s.episodes, 0);
                GameManager.SaveSoon();
                if (done != null) done();
            });
        }
    }
}
