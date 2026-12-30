using System;
using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    [Serializable] public class ItemStack { public string id; public int count; }
    [Serializable] public class CraftJob { public string recipe; public long start, ready; }

    /// <summary>Ein Ding auf dem Hof: Beet, Baum, Stall, Werkstube, Bauwerk, Dekoration oder Hindernis.</summary>
    [Serializable]
    public class PlacedObject
    {
        public int uid;
        public string id;
        public int zone = 1, gx, gy, level = 1;
        public bool rotated;
        public string crop = "", lastCrop = "";
        public long start, ready;
        public bool watered, fertilized, doubled;
        public long lastPet;
        public List<CraftJob> jobs = new List<CraftJob>();
    }

    [Serializable] public class ZoneState { public int id; public bool open; public List<int> freeParcels = new List<int>(); }
    [Serializable] public class QuestProgress { public string id = ""; public List<int> values = new List<int>(); }
    [Serializable] public class SideQuestState { public string giver, title, start, done; public GoalData goal; public int progress, taler, ep; public bool finished; }
    [Serializable] public class DailyTaskState { public string text; public GoalData goal; public int progress, taler, ep; public bool claimed; }
    [Serializable] public class OrderState { public int uid; public string customer, look, greeting; public List<ItemStack> wishes = new List<ItemStack>(); public int taler, ep; public string friend = ""; }
    [Serializable] public class FriendState { public string id; public int hearts, episodes; public string lastGiftDay = ""; }
    [Serializable] public class HelperState { public string id; public long until; public int left, done; public bool paused; }
    [Serializable] public class PetState { public string id, name = ""; public int cuddles; public bool home; public long lastPet; public string lastFind = ""; }
    [Serializable] public class FishState { public string id; public int count, best; }
    [Serializable] public class EventState { public string id = ""; public int year; public List<int> progress = new List<int>(); public List<int> claimed = new List<int>(); public bool letterRead, gift, midnight; }

    [Serializable]
    public class SettingsData
    {
        public float music = 0.8f, nature = 0.7f, sfx = 0.9f, musicPause;
        public bool bigFont, haptics = true, alwaysSunny, batterySaver;
        public string season = "auto";
        /// <summary>Heikes Geburtstag, 0 = noch nicht verraten.</summary>
        public int birthDay, birthMonth;
    }

    [Serializable]
    public class SaveData
    {
        public int version = 1;
        public long created, lastSaved;
        public int nextUid = 1;
        public int level = 1, ep, taler = 150, stars = 3;
        public int water = 30;
        public int currentZone = 1;
        public float heikeX, heikeY;
        public bool strawHat;
        public List<ItemStack> inventory = new List<ItemStack>();
        public List<ItemStack> storage = new List<ItemStack>();
        public List<PlacedObject> objects = new List<PlacedObject>();
        public List<ZoneState> zones = new List<ZoneState>();
        public List<string> repairs = new List<string>();
        public List<ItemStack> counters = new List<ItemStack>();
        public int chapter = 1, questIndex = -1;
        public QuestProgress quest = new QuestProgress();
        public List<SideQuestState> sideQuests = new List<SideQuestState>();
        public long nextSideQuest;
        public string dailyDay = "";
        public List<DailyTaskState> daily = new List<DailyTaskState>();
        public List<OrderState> orders = new List<OrderState>();
        public long nextOrder;
        public List<FriendState> friends = new List<FriendState>();
        public int diaryPages, findings;
        public EventState season = new EventState();
        public List<ItemStack> achievements = new List<ItemStack>();
        public string lastGiftDay = "";
        public int giftIndex;
        public long nextCharmGift, nextPassiveEp;
        public bool letterRead, tutorialDone;
        public string lastTool = "", lastCrop = "walderdbeere";
        public List<string> readLetters = new List<string>();
        public SettingsData settings = new SettingsData();
        public List<HelperState> helpers = new List<HelperState>();
        public long helperTick;
        public string helperCrop = "";
        public List<PetState> pets = new List<PetState>();
        public List<FishState> fish = new List<FishState>();
        public int fishLetters;
        public List<string> moments = new List<string>();
        public long nextMoment, nextFind, nextLuck;
        public List<EventState> seasons = new List<EventState>();
        public bool fishingKnown;
        // Post, Märchenstunde, besondere Tage und Adventskalender
        public List<string> letters = new List<string>(), tales = new List<string>(), days = new List<string>();
        public int freeLetters, adventYear;
        public List<int> adventDoors = new List<int>();
        public long nextLetter, nextTale;
        public string adventShown = "";
        public bool birthdayAsked;
    }
}
