using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    [Serializable] public class ItemData { public string id, name, plural, category, text; public int price, level; }
    [Serializable] public class ItemList { public List<ItemData> items = new List<ItemData>(); }
    [Serializable] public class CropData { public string id, name, plural, text; public int level, seconds, seedCost, ep, yieldAmount; public bool berry, magic, storyOnly; }
    [Serializable] public class CropList { public List<CropData> crops = new List<CropData>(); }
    [Serializable] public class TreeData { public string id, name, fruit, text; public int level, cost, amount, seconds, growSeconds, ep; }
    [Serializable] public class TreeList { public List<TreeData> trees = new List<TreeData>(); }
    [Serializable] public class AnimalData { public string id, name, plural, stable, product, feed, text, petText; public int level, cost, amount, seconds, ep; }
    [Serializable] public class AnimalList { public List<AnimalData> animals = new List<AnimalData>(); }
    [Serializable] public class Ingredient { public string item; public int amount; }
    [Serializable] public class WorkshopData { public string id, name, text; public int level, cost; }
    [Serializable] public class RecipeData { public string id, workshop, name; public int level, seconds, amount, ep; public List<Ingredient> ingredients = new List<Ingredient>(); }
    [Serializable] public class WorkshopList { public List<WorkshopData> workshops = new List<WorkshopData>(); public List<RecipeData> recipes = new List<RecipeData>(); }
    [Serializable] public class BuildingData { public string id, name, text; public int level, cost, w, h, max; public bool buyable; }
    [Serializable] public class UpgradeData { public string target, name, text; public int stage, level, cost, stars; }
    [Serializable] public class BuildingList { public List<BuildingData> buildings = new List<BuildingData>(); public List<UpgradeData> upgrades = new List<UpgradeData>(); }
    [Serializable] public class DecorationData { public string id, name, season, text; public int level, cost, stars, charm, size; public bool rotatable, path; }
    [Serializable] public class DecorationList { public List<DecorationData> decorations = new List<DecorationData>(); }
    [Serializable] public class LevelData { public int level, ep, worth, taler, stars; public string title; }
    [Serializable] public class LevelList { public List<LevelData> levels = new List<LevelData>(); }
    [Serializable] public class ZoneData { public int id, level, cost, parcelCost, parcelLevel, needs, chapter; public string name, text, bonus; public List<string> finds = new List<string>(); public List<DialogueLine> hello = new List<DialogueLine>(); }
    [Serializable] public class RepairData { public string id, name, text; public int zone, cost, level; }
    [Serializable] public class ZoneList { public List<ZoneData> zones = new List<ZoneData>(); public List<RepairData> repairs = new List<RepairData>(); }
    [Serializable] public class DialogueLine { public string speaker, mood, text; }
    [Serializable] public class GoalData { public string type, target; public int amount; }
    [Serializable] public class QuestData
    {
        public string id, title, giver;
        public int taler, ep, stars;
        public List<GoalData> goals = new List<GoalData>();
        public List<DialogueLine> start = new List<DialogueLine>();
        public List<DialogueLine> done = new List<DialogueLine>();
    }
    [Serializable] public class ChapterData
    {
        public int number, level, rewardStars, rewardTaler;
        public string title, place;
        public List<DialogueLine> intro = new List<DialogueLine>();
        public List<QuestData> quests = new List<QuestData>();
        public List<DialogueLine> outro = new List<DialogueLine>();
    }
    [Serializable] public class ChapterList { public List<ChapterData> chapters = new List<ChapterData>(); }
    [Serializable] public class EpisodeData { public string title; public int chapter; public List<DialogueLine> lines = new List<DialogueLine>(); }
    [Serializable] public class FriendData { public string id, name, text; public int chapter; public List<string> gifts = new List<string>(); public List<EpisodeData> episodes = new List<EpisodeData>(); }
    [Serializable] public class FriendList { public List<FriendData> friends = new List<FriendData>(); }
    [Serializable] public class DiaryPage { public string title, text; }
    [Serializable] public class DiaryList { public List<DiaryPage> pages = new List<DiaryPage>(); }
    [Serializable] public class MomentData { public string id, title, item; public int level, chapter, count, taler, zone; public bool fishing; public List<string> helpers = new List<string>(), pets = new List<string>(); public List<DialogueLine> lines = new List<DialogueLine>(); }
    [Serializable] public class MomentList { public List<MomentData> moments = new List<MomentData>(); }
    [Serializable] public class EventTask { public string id, title; public GoalData goal; public int taler, ep, stars; }
    [Serializable] public class SeasonEventData { public string id, name, text, letter, effect; public int from, to; public List<DialogueLine> hello = new List<DialogueLine>(), again = new List<DialogueLine>(); public List<int> months = new List<int>(); public List<string> decorations = new List<string>(); public List<EventTask> tasks = new List<EventTask>(); }
    [Serializable] public class SeasonEventList { public List<SeasonEventData> events = new List<SeasonEventData>(); }
    [Serializable] public class AchievementData { public string id, name, goal, text; public List<int> steps = new List<int>(); }
    [Serializable] public class AchievementList { public List<AchievementData> achievements = new List<AchievementData>(); }
    [Serializable] public class CustomerTexts { public List<string> greetings = new List<string>(), thanks = new List<string>(), goodbyes = new List<string>(), names = new List<string>(); }
    [Serializable] public class SideQuestTemplate { public string giver, type, title, start, done; }
    [Serializable] public class DailyTemplate { public string type, text; }
    [Serializable] public class SideQuestList { public List<SideQuestTemplate> sideQuests = new List<SideQuestTemplate>(); public List<DailyTemplate> daily = new List<DailyTemplate>(); }
    [Serializable] public class FishData { public string id, name, spot, time, text; public int level, weight, pulls, min, max; }
    [Serializable] public class FishList { public List<FishData> fish = new List<FishData>(); public List<string> letters = new List<string>(); }
    [Serializable] public class HelperData { public string id, name, text; public int level; public float wage = 1f; public List<string> skills = new List<string>(), sayings = new List<string>(); public List<DialogueLine> hello = new List<DialogueLine>(); }
    [Serializable] public class HelperList { public List<HelperData> helpers = new List<HelperData>(); }
    [Serializable] public class PetData { public string id, name, house, title, find; public int level; public List<DialogueLine> lines = new List<DialogueLine>(); public List<string> texts = new List<string>(); }
    [Serializable] public class PetList { public List<PetData> pets = new List<PetData>(); }
    [Serializable] public class LetterData { public string id, sender, portrait, text; public int chapter; public ItemStack gift = new ItemStack(); }
    [Serializable] public class LetterList { public List<LetterData> letters = new List<LetterData>(); public List<string> hello = new List<string>(), middle = new List<string>(), bye = new List<string>(); }
    [Serializable] public class TaleData { public string id, title, teller, picture; public List<string> pages = new List<string>(); }
    [Serializable] public class TaleList { public List<TaleData> tales = new List<TaleData>(); }
    /// <summary>Ein besonderer Tag: fester Kalendertag, Abstand zu Ostern oder der wievielte Sonntag eines Monats.</summary>
    [Serializable] public class DayData { public string id, name, text, decoration, effect; public int date, easter, month, weekday, nth, length, chapter; public List<ItemStack> gifts = new List<ItemStack>(); public List<DialogueLine> lines = new List<DialogueLine>(); }
    [Serializable] public class DoorData { public int day; public ItemStack gift = new ItemStack(); public string text; }
    [Serializable] public class CalendarList { public List<DayData> days = new List<DayData>(); public List<DoorData> advent = new List<DoorData>(); public List<DialogueLine> birthday = new List<DialogueLine>(); }
    [Serializable] public class TipList { public List<string> tips = new List<string>(); }

    /// <summary>Lädt alle Datenbanken aus Resources/Data (auf jedem Gerät sofort verfügbar, ganz ohne Dateipfade).</summary>
    public static class GameDatabase
    {
        public static ItemList Items { get; private set; }
        public static CropList Crops { get; private set; }
        public static TreeList Trees { get; private set; }
        public static AnimalList Animals { get; private set; }
        public static WorkshopList Workshops { get; private set; }
        public static BuildingList Buildings { get; private set; }
        public static DecorationList Decorations { get; private set; }
        public static LevelList Levels { get; private set; }
        public static ZoneList Zones { get; private set; }
        public static ChapterList Story { get; private set; }
        public static FriendList Friends { get; private set; }
        public static DiaryList Diary { get; private set; }
        public static MomentList Moments { get; private set; }
        public static SeasonEventList Events { get; private set; }
        public static AchievementList Achievements { get; private set; }
        public static CustomerTexts Customers { get; private set; }
        public static SideQuestList SideQuests { get; private set; }
        public static TipList Tips { get; private set; }
        public static FishList Fish { get; private set; }
        public static HelperList Helpers { get; private set; }
        public static PetList Pets { get; private set; }
        public static LetterList Letters { get; private set; }
        public static TaleList Tales { get; private set; }
        public static CalendarList Calendar { get; private set; }

        private static readonly Dictionary<string, ItemData> items = new Dictionary<string, ItemData>();
        private static readonly Dictionary<string, CropData> crops = new Dictionary<string, CropData>();
        private static readonly Dictionary<string, TreeData> trees = new Dictionary<string, TreeData>();
        private static readonly Dictionary<string, AnimalData> animals = new Dictionary<string, AnimalData>();
        private static readonly Dictionary<string, WorkshopData> workshops = new Dictionary<string, WorkshopData>();
        private static readonly Dictionary<string, RecipeData> recipes = new Dictionary<string, RecipeData>();
        private static readonly Dictionary<string, DecorationData> decorations = new Dictionary<string, DecorationData>();
        private static readonly Dictionary<string, BuildingData> buildings = new Dictionary<string, BuildingData>();
        private static bool loaded;

        public static void EnsureLoaded()
        {
            if (loaded) return;
            Items = Load<ItemList>("items");
            Crops = Load<CropList>("crops");
            Trees = Load<TreeList>("trees");
            Animals = Load<AnimalList>("animals");
            Workshops = Load<WorkshopList>("workshops");
            Buildings = Load<BuildingList>("buildings");
            Decorations = Load<DecorationList>("decorations");
            Levels = Load<LevelList>("levels");
            Zones = Load<ZoneList>("zones");
            Story = Load<ChapterList>("story_chapters");
            Friends = Load<FriendList>("friends");
            Diary = Load<DiaryList>("diary");
            Moments = Load<MomentList>("moments");
            Events = Load<SeasonEventList>("events");
            Achievements = Load<AchievementList>("achievements");
            Customers = Load<CustomerTexts>("customers");
            SideQuests = Load<SideQuestList>("side_quests");
            Tips = Load<TipList>("tips");
            Fish = Load<FishList>("fish");
            Helpers = Load<HelperList>("helpers");
            Pets = Load<PetList>("pets");
            Letters = Load<LetterList>("letters");
            Tales = Load<TaleList>("tales");
            Calendar = Load<CalendarList>("calendar");
            Index(items, Items.items, x => x.id);
            Index(crops, Crops.crops, x => x.id);
            Index(trees, Trees.trees, x => x.id);
            Index(animals, Animals.animals, x => x.id);
            Index(workshops, Workshops.workshops, x => x.id);
            Index(recipes, Workshops.recipes, x => x.id);
            Index(decorations, Decorations.decorations, x => x.id);
            Index(buildings, Buildings.buildings, x => x.id);
            loaded = true;
        }

        public static T Load<T>(string file) where T : class, new()
        {
            var asset = Resources.Load<TextAsset>("Data/" + file);
            if (asset == null)
            {
                Debug.LogError("Datenbank fehlt: Resources/Data/" + file + ".json");
                return new T();
            }
            try
            {
                return JsonUtility.FromJson<T>(asset.text) ?? new T();
            }
            catch (Exception e)
            {
                Debug.LogError("Datenbank fehlerhaft: " + file + ".json – " + e.Message);
                return new T();
            }
        }

        private static void Index<T>(Dictionary<string, T> target, List<T> list, Func<T, string> key)
        {
            target.Clear();
            foreach (T entry in list) target[key(entry)] = entry;
        }

        private static T Find<T>(Dictionary<string, T> d, string id) where T : class
        {
            EnsureLoaded();
            T v;
            return id != null && d.TryGetValue(id, out v) ? v : null;
        }

        public static ItemData Item(string id) { return Find(items, id); }
        public static CropData Crop(string id) { return Find(crops, id); }
        public static TreeData Tree(string id) { return Find(trees, id); }
        public static AnimalData Animal(string id) { return Find(animals, id); }
        public static WorkshopData Workshop(string id) { return Find(workshops, id); }
        public static RecipeData Recipe(string id) { return Find(recipes, id); }
        public static DecorationData Decoration(string id) { return Find(decorations, id); }
        public static BuildingData Building(string id) { return Find(buildings, id); }
        public static ZoneData Zone(int id) { EnsureLoaded(); return Zones.zones.Find(z => z.id == id); }
        public static RepairData Repair(string id) { EnsureLoaded(); return Zones.repairs.Find(r => r.id == id); }
        public static FriendData Friend(string id) { EnsureLoaded(); return Friends.friends.Find(f => f.id == id); }

        public static FishData FishKind(string id) { EnsureLoaded(); return Fish.fish.Find(f => f.id == id); }
        public static HelperData Helper(string id) { EnsureLoaded(); return Helpers.helpers.Find(h => h.id == id); }
        public static PetData Pet(string id) { EnsureLoaded(); return Pets.pets.Find(p => p.id == id); }

        public static string ItemName(string id, int amount = 1)
        {
            ItemData d = Item(id);
            return d == null ? id : amount == 1 ? d.name : d.plural;
        }

        public static string SpeakerName(string id)
        {
            switch (id)
            {
                case "heike": return "Heike";
                case "puenktchen": return "Pünktchen";
                case "erzaehler": return "";
                default:
                    FriendData f = Friend(id);
                    if (f != null) return f.name;
                    HelperData h = Helper(id);
                    return h != null ? h.name : id;
            }
        }
    }
}
