using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Hofladen: Hier sucht man aus, womit das eigene Reich wächst – hinstellen darf man es, wo man möchte.</summary>
    public class ShopUI : UIWindow
    {
        public static ShopUI Instance { get; private set; }
        protected override string Title { get { return "Hofladen"; } }
        protected override Vector2 Size { get { return new Vector2(1700, 930); } }

        private int tab;
        private RectTransform content, tabRoot;
        private ScrollRect scroll;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            tabRoot = UIFactory.Rect("Reiter", frame, 0, 340, 10, 10);
            content = UIFactory.Scroll(frame, 0, -66, 1570, 720, out scroll);
        }

        public void OpenTab(int t) { tab = t; Open(); }

        private void Tabs()
        {
            UIFactory.Clear(tabRoot);
            string[] icons = { "icon_saat", "tree_apfelbaum_1", "icon_futter", "icon_haus", "icon_charme", "icon_lager", "item_feenduenger" };
            for (int i = 0; i < 7; i++)
            {
                int n = i;
                Image t = UIFactory.Panel(tabRoot, i == tab ? "ui_tab_on" : "ui_tab", -660 + i * 220, 0, 216, 78);
                var b = t.gameObject.AddComponent<Button>();
                b.targetGraphic = t;
                t.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => { tab = n; Refresh(); scroll.verticalNormalizedPosition = 1f; });
                UIFactory.Image("Bild", t.transform, icons[i], -72, 0, 56, 56);
                TextMeshProUGUI l = UIFactory.Text(t.transform, i < 6 ? ShopManager.Tabs[i] : "Zauber", 28, 0, 134, 50, 28, TextAlignmentOptions.Center, true);
                if (i != tab) l.color = UIFactory.Cream;
            }
        }

        public override void Refresh()
        {
            Tabs();
            UIFactory.Clear(content);
            if (tab == 6) { Magic(); return; }
            List<BuildDef> list = ShopManager.Items(tab);
            if (list.Count == 0) UIFactory.Top(UIFactory.Text(content, "Dein Lager ist leer.\nAlles, was du einlagerst, wartet hier auf einen neuen Platz.", 0, 0, 1000, 160, 34).rectTransform, 0, 220);
            for (int i = 0; i < list.Count; i++) Card(list[i], i);
            UIFactory.SetHeight(content, 20 + (list.Count + 3) / 4 * 372);
        }

        private void Card(BuildDef d, int i)
        {
            string why = FarmGridManager.WhyNot(d);
            bool locked = d.Level > GameManager.Save.level && FarmGridManager.StoredCount(d.Id) == 0;
            Image card = UIFactory.Panel(content, locked ? "ui_card_dark" : "ui_card", 0, 0, 380, 360);
            UIFactory.Top(card.rectTransform, -585 + i % 4 * 390, 6 + i / 4 * 372);
            Image pic = UIFactory.Image(d.Id, card.transform, BuildCatalog.SpriteKey(d, d.Kind == BuildKind.Tree ? new PlacedObject { id = d.Id, ready = 1 } : null), 8, 76, 270, 170);
            if (locked) pic.color = new Color(0.75f, 0.7f, 0.66f, 0.7f);
            UIFactory.Text(card.transform, d.Name, 0, -30, 350, 42, 30, TextAlignmentOptions.Center, true);
            UIFactory.Text(card.transform, d.Text, 0, -74, 344, 52, 20).color = UIFactory.InkSoft;
            if (d.Charm > 0)
            {
                UIFactory.Image("Charme", card.transform, "icon_charme", -150, 150, 42, 42);
                UIFactory.Text(card.transform, "+" + d.Charm, -104, 150, 60, 34, 24);
            }
            UIFactory.Text(card.transform, d.W + "x" + d.H, 146, 150, 70, 30, 22).color = UIFactory.InkSoft;
            int stored = FarmGridManager.StoredCount(d.Id);
            if (locked)
            {
                UIFactory.Image("Schloss", card.transform, "icon_schloss", -80, -136, 50, 50);
                UIFactory.Text(card.transform, why, 30, -136, 200, 44, 28);
                return;
            }
            if (stored > 0) UIFactory.Text(card.transform, "Im Lager: " + stored, -94, -136, 170, 44, 25);
            else if (d.Cost > 0 || d.Stars > 0) UIFactory.Price(card.transform, FarmGridManager.CostOf(d), d.Stars, -92, -136, 34);
            Button b = UIFactory.Button(card.transform, why == "Schon gebaut" ? "ui_btn_grey" : "ui_btn_green", why == "Schon gebaut" ? "Steht schon" : "Bauen", 86, -134, 176, 72, () =>
            {
                Close();
                BuildMode.Instance.StartBuild(d);
            }, 28);
            b.interactable = why.Length == 0;
        }

        private void Magic()
        {
            string[] ids = { "feenduenger", "zaubergiesskanne", "feenduenger" };
            int[] amounts = { 1, 1, 5 };
            int[] stars = { 1, 1, 4 };
            for (int i = 0; i < 3; i++)
            {
                int n = i;
                Image card = UIFactory.Panel(content, "ui_card", 0, 0, 440, 520);
                UIFactory.Top(card.rectTransform, -480 + i * 480, 40);
                UIFactory.Image(ids[i], card.transform, "item_" + ids[i], 0, 110, 210, 200);
                UIFactory.Text(card.transform, amounts[i] + "x " + GameDatabase.ItemName(ids[i], amounts[i]), 0, -24, 400, 54, 34, TextAlignmentOptions.Center, true);
                UIFactory.Text(card.transform, GameDatabase.Item(ids[i]).text, 0, -86, 390, 70, 24);
                Button b = UIFactory.Button(card.transform, "ui_btn_gold", stars[i].ToString(), 0, -190, 220, 90, () => { ShopManager.BuyMagic(ids[n], amounts[n], stars[n]); Refresh(); }, 40, "icon_stern");
                b.interactable = GameManager.Save.stars >= stars[i];
            }
            UIFactory.Top(UIFactory.Text(content, "Sternentaler bekommst du für Level, Kapitel, Freundschaften und Erfolge. Hier kostet nichts echtes Geld.", 0, 0, 1300, 60, 26).rectTransform, 0, 590);
            UIFactory.SetHeight(content, 680);
        }
    }
}
