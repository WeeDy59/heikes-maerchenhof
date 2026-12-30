using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Freundschaftsbuch: täglich ein kleines Geschenk, acht Geschichten je Person.</summary>
    public class FriendsUI : UIWindow
    {
        public static FriendsUI Instance { get; private set; }
        protected override string Title { get { return "Freunde im Tal"; } }
        protected override Vector2 Size { get { return new Vector2(1660, 920); } }

        private RectTransform content, side;
        private ScrollRect scroll;
        private string selected = "fridolin";
        private int part = -1;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            content = UIFactory.Scroll(frame, -500, -34, 580, 750, out scroll);
            side = UIFactory.Rect("Freund", frame, 290, -34, 960, 750);
        }

        public void OpenFor(string id) { selected = id; part = -1; Open(); }

        public override void Refresh()
        {
            UIFactory.Clear(content);
            List<FriendData> all = GameDatabase.Friends.friends;
            for (int i = 0; i < all.Count; i++)
            {
                FriendData f = all[i];
                bool known = FriendshipSystem.IsKnown(f.id);
                Image card = UIFactory.Panel(content, f.id == selected ? "ui_card_sel" : known ? "ui_card" : "ui_card_dark", 0, 0, 560, 146);
                UIFactory.Top(card.rectTransform, 0, 4 + i * 152);
                Image face = UIFactory.Image("Gesicht", card.transform, "portrait_" + f.id + "_froehlich", -204, 4, 124, 130);
                if (!known) face.color = new Color(0.25f, 0.18f, 0.16f, 0.55f);
                UIFactory.Text(card.transform, known ? f.name : "Noch unbekannt", 25, 26, 300, 46, 31, TextAlignmentOptions.Left, true);
                int h = FriendshipSystem.State(f.id).hearts;
                if (known)
                {
                    UIFactory.Image("Herz", card.transform, "icon_herz", -106, -30, 44, 44);
                    UIFactory.Text(card.transform, h.ToString(), -30, -30, 90, 40, 30, TextAlignmentOptions.Left);
                }
                else UIFactory.Text(card.transform, "Lernst du in Kapitel " + f.chapter + " kennen", 60, -28, 370, 40, 23, TextAlignmentOptions.Left);
                if (known && (FriendshipSystem.EpisodeReady(f.id) || FriendshipSystem.CanGift(f.id))) UIFactory.Image("Hinweis", card.transform, FriendshipSystem.EpisodeReady(f.id) ? "icon_brief" : "icon_geschenk", 228, 0, 58, 58);
                var b = card.gameObject.AddComponent<Button>();
                b.targetGraphic = card;
                card.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => { selected = f.id; part = -1; Refresh(); });
            }
            UIFactory.SetHeight(content, 10 + all.Count * 152);
            Side();
        }

        private void Side()
        {
            UIFactory.Clear(side);
            FriendData f = GameDatabase.Friend(selected);
            if (f == null) return;
            UIFactory.Panel(side, "ui_card", 0, 0, 970, 750, false);
            bool known = FriendshipSystem.IsKnown(f.id);
            Image face = UIFactory.Image("Bild", side, "portrait_" + f.id + (known ? "_froehlich" : "_neugierig"), -300, 204, 300, 322);
            if (!known)
            {
                face.color = new Color(0.25f, 0.18f, 0.16f, 0.55f);
                UIFactory.Text(side, "Diese Bekanntschaft wartet noch in der Geschichte auf dich.", 170, 170, 520, 160, 32);
                return;
            }
            FriendState s = FriendshipSystem.State(f.id);
            UIFactory.Text(side, f.name, 160, 316, 560, 60, 42, TextAlignmentOptions.Center, true);
            UIFactory.Text(side, f.text, 160, 222, 560, 120, 27).color = UIFactory.InkSoft;
            int step = s.episodes;
            UIFactory.Bar bar = UIFactory.Progress(side, 160, 122, 500, 46, "ui_bar_fill", 25);
            if (step < FriendshipSystem.Steps.Length) bar.Set(s.hearts / (float)FriendshipSystem.Steps[step], Mathf.Min(s.hearts, FriendshipSystem.Steps[step]) + " von " + FriendshipSystem.Steps[step] + " Herzen");
            else bar.Set(1f, "Freunde fürs Leben");
            if (part < 0) part = step < 4 ? 0 : 1;
            for (int i = 0; i < 2; i++)
            {
                int p = i;
                Image t = UIFactory.Panel(side, part == i ? "ui_tab_on" : "ui_tab", i == 0 ? -232 : 232, 26, 440, 66);
                var tb = t.gameObject.AddComponent<Button>();
                tb.targetGraphic = t;
                t.gameObject.AddComponent<CozyButton>();
                tb.onClick.AddListener(() => { part = p; Side(); });
                TextMeshProUGUI l = UIFactory.Text(t.transform, i == 0 ? "Geschichten 1 bis 4" : "Geschichten 5 bis 8", 0, 0, 400, 44, 26, TextAlignmentOptions.Center, true);
                if (part != i) l.color = UIFactory.Cream;
            }
            for (int i = part * 4; i < part * 4 + 4; i++)
            {
                int n = i;
                bool later = i >= step && GameManager.Save.chapter <= f.episodes[i].chapter;
                bool read = i < step;
                bool ready = i == step && FriendshipSystem.EpisodeReady(f.id);
                Button b = UIFactory.Button(side, ready ? "ui_btn_gold" : read ? "ui_btn_wood" : "ui_btn_grey", read || ready ? f.episodes[i].title : later ? "Nach Kapitel " + f.episodes[i].chapter : "Geschichte " + (i + 1), i % 2 == 0 ? -232 : 232, -58 - i % 4 / 2 * 90, 446, 82, () =>
                {
                    Close();
                    if (n < s.episodes) DialogueSystem.Play(f.episodes[n].title, f.episodes[n].lines);
                    else FriendshipSystem.PlayEpisode(f.id, null);
                }, 26);
                b.interactable = read || ready;
            }
            bool can = FriendshipSystem.CanGift(f.id);
            UIFactory.Text(side, can ? "Heute etwas schenken? Darüber freut sich " + f.name + " besonders:" : "Das heutige Geschenk hat große Freude gemacht. Morgen wieder!", 0, -218, 900, 42, 26);
            for (int i = 0; i < f.gifts.Count; i++)
            {
                string g = f.gifts[i];
                int have = InventoryManager.Count(g);
                float x = (i - (f.gifts.Count - 1) * 0.5f) * 150;
                Image card = UIFactory.Panel(side, "ui_card_sel", x, -306, 136, 104);
                Image pic = UIFactory.Image(g, card.transform, "item_" + g, -20, 0, 80, 76);
                if (have == 0 || !can) pic.color = new Color(1, 1, 1, 0.45f);
                UIFactory.Text(card.transform, have.ToString(), 42, -20, 50, 34, 26);
                var b = card.gameObject.AddComponent<Button>();
                b.targetGraphic = card;
                card.gameObject.AddComponent<CozyButton>();
                b.interactable = can && have > 0;
                b.onClick.AddListener(() => { if (FriendshipSystem.Gift(f.id, g)) { AudioManager.Play("glitzer"); Refresh(); } });
            }
        }
    }
}
