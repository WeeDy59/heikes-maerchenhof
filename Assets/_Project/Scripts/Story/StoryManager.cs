using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Erzählt „Das Geheimnis des Erdbeertals“ und wie es danach weitergeht: 48 Kapitel, 288 Aufgaben, dazu Tagebuchseiten und Freundschaften.</summary>
    public class StoryManager : MonoBehaviour
    {
        public static StoryManager Instance { get; private set; }

        /// <summary>Zeigt Belohnungen nach Aufgaben oder Kapiteln an (Titel, Text, Taler, Sternentaler, Erfahrung).</summary>
        public static Action<string, string, int, int, int> RewardPresenter;

        /// <summary>So viele Sekunden bleibt es nach einer Überraschung ruhig, damit Feuerwerk, Geschenk und Gäste nicht übereinander purzeln.</summary>
        private const float Breather = 15f;
        private float tick = 1f, quiet;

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
            // Ab dem zweiten Kapitel kennt sich Heike aus: Erst dann kommen Post, Feste, Geburtstag und das Neujahrsgeschenk.
            if (GameManager.Save.chapter > 1) GameManager.Save.tutorialDone = true;
            DecorationSystem.Tick();
            ForageSystem.Tick();
            QuestManager.Tick();
            CustomerOrderSystem.Tick();
            if (UIWindow.AnyOpen || DialogueSystem.Busy || !GameManager.Save.letterRead || Advance()) return;
            if (quiet > 0f) quiet -= tick;
            else if (NewYearSystem.Tick() || CalendarSystem.Tick() || PostSystem.Tick() || PetSystem.Tick() || MomentSystem.Tick()) quiet = Breather;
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
                if (c.number == 20) extra = "\nDu bist jetzt die Hüterin des Sternensees!";
                if (c.number == 24) extra = "\nDer Zirkus Sternenzelt kommt jetzt jeden Sommer wieder.";
                if (c.number == 28) extra = "\nHundert Lichter brennen, und eines davon ist deins. Aber wer klopft denn da am Gartentor?";
                if (c.number == 38) extra = "\nVom Bach bis ans Meer: Du bist jetzt das Herz des Tals!";
                if (c.number == 48) extra = "\nDas große Buch hat keine letzte Seite. Dein Hof lebt für immer weiter, und jeden Tag schreibst du eine neue Zeile dazu.";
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

    /// <summary>Hofgeschichten: kleine Augenblicke, die zwischendurch von selbst passieren, wenn gerade nichts anderes ansteht.</summary>
    public static class MomentSystem
    {
        private const int First = 480, Between = 1500;

        public static bool Seen(string id) { return GameManager.Save.moments.Contains(id); }

        public static bool CanHappen(MomentData m)
        {
            SaveData s = GameManager.Save;
            if (Seen(m.id) || s.level < m.level || s.chapter < m.chapter) return false;
            if (m.fishing && s.fish.Count == 0 || m.zone > 0 && !ZoneManager.IsOpen(m.zone)) return false;
            return m.helpers.TrueForAll(HelperSystem.IsHired) && m.pets.TrueForAll(p => PetSystem.State(p) != null);
        }

        /// <summary>Etwa alle fünfundzwanzig Minuten eine Geschichte, nie zwei hintereinander.</summary>
        public static bool Tick()
        {
            SaveData s = GameManager.Save;
            if (s.level < 2) return false;
            if (s.nextMoment == 0) s.nextMoment = GameTime.Now + First;
            if (GameTime.Now < s.nextMoment) return false;
            MomentData m = GameDatabase.Moments.moments.Find(CanHappen);
            if (m == null) return false;
            s.nextMoment = GameTime.Now + Between;
            DialogueSystem.Play(m.title, Lines(m), () =>
            {
                if (Seen(m.id)) return;
                s.moments.Add(m.id);
                InventoryManager.Add(m.item, m.count);
                GameManager.Earn(m.taler);
                GameManager.Count("moment", 1);
                LevelSystem.AddEp(8 + m.level * 3);
                EventBus.RaiseToast("Eine kleine Aufmerksamkeit: " + m.count + "x " + GameDatabase.ItemName(m.item, m.count) + " und " + UIFactory.Number(m.taler) + " Hof-Taler", "item_" + m.item);
                GameManager.SaveSoon();
            });
            return true;
        }

        /// <summary>Setzt die Namen ein, die Hund und Katze auf diesem Hof tragen.</summary>
        public static List<DialogueLine> Lines(MomentData m)
        {
            var list = new List<DialogueLine>();
            foreach (DialogueLine l in m.lines)
                list.Add(new DialogueLine { speaker = l.speaker, mood = l.mood, text = l.text.Replace("{hund}", PetSystem.Name("hund")).Replace("{katze}", PetSystem.Name("katze")) });
            return list;
        }
    }

    /// <summary>Freundschaft mit den Bewohnern: Geschenke, Gefallen und je acht kleine Geschichten.</summary>
    public static class FriendshipSystem
    {
        public static readonly int[] Steps = { 2, 5, 9, 14, 20, 27, 35, 44 };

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
            LevelSystem.AddEp(Mathf.Max(5, LevelSystem.Worth(GameManager.Save.level) / 40));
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
            return s != null && s.episodes < Steps.Length && s.hearts >= Steps[s.episodes] && GameManager.Save.chapter > GameDatabase.Friend(id).episodes[s.episodes].chapter;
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
                LevelSystem.AddEp(LevelSystem.Worth(GameManager.Save.level) / 12);
                if (StoryManager.RewardPresenter != null) StoryManager.RewardPresenter("Freundschaft", "„" + e.title + "“", 0, 1 + s.episodes, 0);
                GameManager.SaveSoon();
                if (done != null) done();
            });
        }
    }
}
