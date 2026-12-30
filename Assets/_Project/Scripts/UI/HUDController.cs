using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Anzeige während des Spiels: Level, Taler, Aufgabe, Werkzeuge und Menüknöpfe.</summary>
    public class HUDController : MonoBehaviour
    {
        public static HUDController Instance { get; private set; }

        private TextMeshProUGUI level, title, taler, stars, charm, water, questTitle, questGoals;
        private UIFactory.Bar ep;
        private Image questFace, seedIcon, fertIcon;
        private RectTransform questCard, badgeQuest, badgeShop, badgeGift, badgeHelper, badgeFriends, badgeOrders;
        private readonly Button[] tools = new Button[6];
        private RectTransform root, toolRoot;
        private float tick;
        private int shownTaler = -1;

        private void Awake() { Instance = this; }

        private void OnEnable()
        {
            EventBus.WalletChanged += Refresh;
            EventBus.QuestsChanged += RefreshQuest;
            EventBus.SettingsChanged += Refresh;
        }

        private void OnDisable()
        {
            EventBus.WalletChanged -= Refresh;
            EventBus.QuestsChanged -= RefreshQuest;
            EventBus.SettingsChanged -= Refresh;
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        private void Start()
        {
            root = UIFactory.Stretch("Anzeige", transform);
            root.SetAsFirstSibling();
            BuildTop();
            BuildMenu();
            BuildTools();
            BuildQuest();
            Refresh();
            RefreshQuest();
        }

        private RectTransform Corner(string name, float ax, float ay)
        {
            RectTransform r = UIFactory.Rect(name, root, 0, 0, 0, 0);
            r.anchorMin = r.anchorMax = new Vector2(ax, ay);
            return r;
        }

        private void BuildTop()
        {
            RectTransform tl = Corner("Oben links", 0, 1);
            Button face = UIFactory.Round(tl, "gold", "icon_ep", 82, -78, 136, () => ProfileUI.Instance.Open());
            level = UIFactory.Text(face.transform, "1", 0, 0, 80, 70, 46, TextAlignmentOptions.Center, true);
            Image plate = UIFactory.Panel(tl, "ui_pill", 330, -52, 380, 62);
            plate.transform.SetAsFirstSibling();
            title = UIFactory.Text(plate.transform, "", 14, 3, 296, 46, 27, TextAlignmentOptions.Center, true);
            ep = UIFactory.Progress(tl, 322, -106, 350, 36, "ui_bar_fill_gold", 22);

            RectTransform tr = Corner("Oben rechts", 1, 1);
            taler = Pill(tr, "icon_taler", -172, -52, 270);
            stars = Pill(tr, "icon_stern", -430, -52, 200);
            charm = Pill(tr, "icon_charme", -650, -52, 200);
        }

        private static TextMeshProUGUI Pill(Transform p, string icon, float x, float y, float w)
        {
            Image i = UIFactory.Panel(p, "ui_pill", x, y, w, 72);
            UIFactory.Image(icon, i.transform, icon, -w * 0.5f + 34, 2, 76, 76);
            return UIFactory.Text(i.transform, "0", 28, 3, w - 100, 54, 36);
        }

        private RectTransform Badge(Transform button)
        {
            Image b = UIFactory.Image("Hinweis", button, "ui_badge", 40, 42, 40, 40);
            b.gameObject.SetActive(false);
            return b.rectTransform;
        }

        private void BuildMenu()
        {
            RectTransform r = Corner("Menü rechts", 1, 0);
            const float s = 118;
            Button shop = UIFactory.Round(r, "gold", "icon_laden", -86, 88, 148, () => ShopUI.Instance.Open());
            badgeShop = Badge(shop.transform);
            UIFactory.Round(r, "wood", "icon_scheune", -226, 74, s, () => BarnUI.Instance.Open());
            Button orders = UIFactory.Round(r, "wood", "icon_handschlag", -350, 74, s, () => OrdersUI.Instance.Open());
            badgeOrders = Badge(orders.transform);
            UIFactory.Round(r, "wood", "icon_bauen", -474, 74, s, () => FarmInteractionController.Instance.SetTool(FarmInteractionController.Instance.Tool == FarmTool.Umbauen ? FarmTool.Hand : FarmTool.Umbauen));
            Button quest = UIFactory.Round(r, "wood", "icon_quest", -74, 224, s, () => QuestBookUI.Instance.Open());
            badgeQuest = Badge(quest.transform);
            UIFactory.Round(r, "wood", "icon_karte", -74, 348, s, () => ZoneMapUI.Instance.Open());
            Button friends = UIFactory.Round(r, "wood", "icon_herz", -74, 472, s, () => FriendsUI.Instance.Open());
            badgeFriends = Badge(friends.transform);
            Button gift = UIFactory.Round(r, "wood", "icon_geschenk", -74, 596, s, () => GiftUI.Instance.Open());
            badgeGift = Badge(gift.transform);
            Button helper = UIFactory.Round(r, "wood", "item_helfer", -74, 720, s, () => HelferUI.Instance.Open());
            badgeHelper = Badge(helper.transform);
            RectTransform tr = Corner("Einstellungen", 1, 1);
            UIFactory.Round(tr, "wood", "icon_einstellungen", -74, -160, 100, () => SettingsUI.Instance.Open());
        }

        private void BuildTools()
        {
            toolRoot = Corner("Werkzeuge", 0, 0);
            string[] icons = { "icon_hand", "icon_saat", "icon_wasser", "item_hofmist", "icon_ernte" };
            for (int i = 0; i < icons.Length; i++)
            {
                int n = i;
                tools[i] = UIFactory.Round(toolRoot, "cream", icons[i], 80 + i * 126, 78, 118, () => ToolClicked((FarmTool)n));
            }
            seedIcon = UIFactory.Image("Saatgut", tools[1].transform, "", 34, -32, 58, 58);
            fertIcon = tools[3].transform.Find("Symbol").GetComponent<Image>();
            water = UIFactory.Text(tools[2].transform, "", 0, -46, 110, 34, 26);
            water.color = UIFactory.Cream;
            water.outlineWidth = 0.25f;
            water.outlineColor = new Color32(40, 80, 120, 255);
        }

        private static void ToolClicked(FarmTool t)
        {
            FarmInteractionController c = FarmInteractionController.Instance;
            if (t == FarmTool.Saeen) { SeedPickerUI.Instance.OpenFor(null); return; }
            if (t == FarmTool.Duengen) { SeedPickerUI.Instance.OpenFertilizer(null); return; }
            c.SetTool(c.Tool == t ? FarmTool.Hand : t);
        }

        private void BuildQuest()
        {
            RectTransform l = Corner("Aufgabe", 0, 1);
            Image card = UIFactory.Panel(l, "ui_card", 236, -236, 444, 178);
            questCard = card.rectTransform;
            var b = card.gameObject.AddComponent<Button>();
            b.targetGraphic = card;
            card.gameObject.AddComponent<CozyButton>();
            b.onClick.AddListener(() => QuestBookUI.Instance.Open());
            questFace = UIFactory.Image("Gesicht", card.transform, "", -160, 6, 126, 146);
            questTitle = UIFactory.Text(card.transform, "", 58, 54, 300, 46, 27, TextAlignmentOptions.Left, true);
            questGoals = UIFactory.Text(card.transform, "", 58, -24, 300, 104, 24, TextAlignmentOptions.TopLeft);
        }

        public void SetVisible(bool on) { if (root != null) root.gameObject.SetActive(on); }

        private void Update()
        {
            tick -= Time.unscaledDeltaTime;
            if (tick > 0f || !GameManager.Ready || root == null) return;
            tick = 0.5f;
            SaveData s = GameManager.Save;
            badgeQuest.gameObject.SetActive(QuestManager.AnyClaimable || AchievementSystem.AnyClaimable || AdventSystem.Waiting || TaleSystem.Waiting != null);
            badgeGift.gameObject.SetActive(DailyRewardSystem.Available);
            badgeFriends.gameObject.SetActive(s.friends.Exists(f => FriendshipSystem.EpisodeReady(f.id)));
            badgeHelper.gameObject.SetActive(HelperSystem.AnyIdle);
            badgeOrders.gameObject.SetActive(s.orders.Exists(CustomerOrderSystem.CanServe));
            badgeShop.gameObject.SetActive(s.storage.Count > 0);
            RefreshQuest();
        }

        public void Refresh()
        {
            if (root == null || !GameManager.Ready) return;
            SaveData s = GameManager.Save;
            level.text = s.level.ToString();
            title.text = LevelSystem.Title;
            int need = LevelSystem.Needed(s.level);
            ep.Set(s.ep / (float)need, UIFactory.Number(s.ep) + " / " + UIFactory.Number(need));
            taler.text = UIFactory.Number(s.taler);
            if (shownTaler >= 0 && s.taler > shownTaler) CozyTween.Punch(taler.transform, 0.12f);
            shownTaler = s.taler;
            stars.text = UIFactory.Number(s.stars);
            charm.text = UIFactory.Number(DecorationSystem.Charm);
            water.text = s.water + "/" + CropSystem.TankSize;
            FarmInteractionController c = FarmInteractionController.Instance;
            if (c == null) return;
            for (int i = 0; i < 5; i++) UIFactory.SetSprite((Image)tools[i].targetGraphic, (int)c.Tool == i ? "ui_round_green" : "ui_round_cream");
            UIFactory.SetSprite(seedIcon, "item_" + c.SowCrop);
            UIFactory.SetSprite(fertIcon, "item_" + c.FertilizerItem);
            toolRoot.gameObject.SetActive(c.Tool != FarmTool.Umbauen);
        }

        public void RefreshQuest()
        {
            if (questCard == null || !GameManager.Ready) return;
            ChapterData c = QuestManager.Chapter;
            QuestData q = QuestManager.Main;
            if (c == null)
            {
                questCard.gameObject.SetActive(false);
                return;
            }
            UIFactory.SetSprite(questFace, q == null ? "portrait_puenktchen_neugierig" : DialogueUI.Portrait(q.giver, "froehlich"));
            questTitle.text = q == null ? "Kapitel " + c.number : q.title;
            if (q == null) { questGoals.text = GameManager.Save.level >= c.level ? "Gleich geht es los!" : "Beginnt mit Level " + c.level + ". Genieß bis dahin einfach deinen Hof!"; return; }
            string t = "";
            for (int i = 0; i < q.goals.Count; i++)
            {
                int v = QuestManager.Value(q, i);
                bool done = v >= q.goals[i].amount;
                bool counts = q.goals[i].amount > 1 && q.goals[i].type != "zone" && q.goals[i].type != "upgrade";
                string line = QuestManager.Describe(q.goals[i]) + (counts ? " " + v + "/" + q.goals[i].amount : "");
                t += (t.Length > 0 ? "\n" : "") + (done ? "<color=#4A7A2A>" + line + " – fertig</color>" : line);
            }
            questGoals.text = t;
        }
    }
}
