using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Scheune mit Markt: suchen, sortieren, verkaufen – und sehen, was heute besonders gefragt ist.</summary>
    public class BarnUI : UIWindow
    {
        public static BarnUI Instance { get; private set; }
        protected override string Title { get { return "Scheune und Markt"; } }
        protected override Vector2 Size { get { return new Vector2(1720, 940); } }

        private static readonly string[] Cats = { "alles", "feld", "obst", "tier", "fisch", "leckerei", "futter", "besonderes" };
        private static readonly string[] CatNames = { "Alles", "Feld", "Obst", "Tiere", "Fisch", "Lecker", "Futter", "Besonderes" };
        private static readonly string[] Sorts = { "name", "menge", "wert" };
        private static readonly string[] SortNames = { "Name", "Menge", "Wert" };

        private int cat, sort;
        private string search = "", selected = "";
        private int amount = 1;
        private RectTransform content, tabs, side, wanted;
        private ScrollRect scroll;
        private Button sortButton;

        private PlacedObject from;

        // Über den Knopf unten rechts geöffnet, meint „Verschieben“ die Scheune, sonst das angetippte Gebäude.
        protected override PlacedObject MoveTarget { get { return from ?? GameManager.Save.objects.Find(o => o.id == "scheune" && o.zone == GameManager.Save.currentZone); } }

        protected override void Awake() { Instance = this; }
        public void OpenFor(PlacedObject o) { from = o; Open(); }
        protected override void OnClosed() { from = null; }

        protected override void Build()
        {
            tabs = UIFactory.Rect("Reiter", frame, -250, 340, 10, 10);
            UIFactory.Input(frame, "Suchen …", -560, 262, 420, 72, v => { search = v; List(); });
            sortButton = UIFactory.Button(frame, "ui_btn_wood", "Name", -190, 262, 260, 72, () => { sort = (sort + 1) % 3; UIFactory.Label(sortButton).text = SortNames[sort]; List(); }, 28, "icon_sortieren");
            content = UIFactory.Scroll(frame, -262, -112, 1060, 640, out scroll);
            side = UIFactory.Rect("Auswahl", frame, 570, -112, 460, 620);
            wanted = UIFactory.Rect("Gefragt", frame, 570, 290, 460, 170);
        }

        public override void Refresh()
        {
            UIFactory.Clear(tabs);
            for (int i = 0; i < Cats.Length; i++)
            {
                int n = i;
                Image t = UIFactory.Panel(tabs, i == cat ? "ui_tab_on" : "ui_tab", -468 + i * 135, 0, 133, 70);
                var b = t.gameObject.AddComponent<Button>();
                b.targetGraphic = t;
                t.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => { cat = n; Refresh(); });
                TextMeshProUGUI l = UIFactory.Text(t.transform, CatNames[i], 0, 0, 121, 46, 23, TextAlignmentOptions.Center, true);
                if (i != cat) l.color = UIFactory.Cream;
            }
            UIFactory.Clear(wanted);
            UIFactory.Panel(wanted, "ui_card", 0, 0, 470, 176, false);
            UIFactory.Text(wanted, "Heute besonders gefragt!", 0, 58, 430, 40, 27, TextAlignmentOptions.Center, true).color = UIFactory.Bad;
            List<string> w = MarketSimulator.Wanted;
            for (int i = 0; i < w.Count; i++)
            {
                float x = (i - (w.Count - 1) * 0.5f) * 145;
                UIFactory.Image(w[i], wanted, "item_" + w[i], x, 0, 84, 76);
                UIFactory.Text(wanted, GameDatabase.ItemName(w[i]), x, -56, 138, 40, 21);
            }
            List();
        }

        private void List()
        {
            UIFactory.Clear(content);
            List<ItemStack> items = InventoryManager.List(Cats[cat], search, Sorts[sort]);
            if (items.Count == 0) UIFactory.Top(UIFactory.Text(content, "Hier ist noch nichts eingelagert.", 0, 0, 800, 80, 32).rectTransform, 0, 200);
            for (int i = 0; i < items.Count; i++)
            {
                ItemStack s = items[i];
                Image card = UIFactory.Panel(content, s.id == selected ? "ui_card_sel" : "ui_card", 0, 0, 202, 208);
                UIFactory.Top(card.rectTransform, -416 + i % 5 * 208, 4 + i / 5 * 214);
                UIFactory.Image(s.id, card.transform, "item_" + s.id, 0, 30, 118, 104);
                UIFactory.Text(card.transform, GameDatabase.ItemName(s.id, s.count), 0, -46, 184, 34, 22);
                UIFactory.Text(card.transform, UIFactory.Number(s.count), 0, -78, 184, 34, 27, TextAlignmentOptions.Center, true);
                if (MarketSimulator.IsWanted(s.id)) UIFactory.Image("Gefragt", card.transform, "icon_gefragt", 72, 74, 50, 50);
                var b = card.gameObject.AddComponent<Button>();
                b.targetGraphic = card;
                card.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => { selected = s.id; amount = 1; List(); });
            }
            UIFactory.SetHeight(content, 10 + (items.Count + 4) / 5 * 214);
            Side();
        }

        private void Side()
        {
            UIFactory.Clear(side);
            UIFactory.Panel(side, "ui_card", 0, 0, 470, 620, false);
            int have = selected.Length > 0 ? InventoryManager.Count(selected) : 0;
            if (have <= 0) { UIFactory.Text(side, "Tippe etwas an, um es dir genauer anzusehen oder am Markt zu verkaufen.", 0, 0, 400, 200, 30); return; }
            ItemData d = GameDatabase.Item(selected);
            amount = Mathf.Clamp(amount, 1, have);
            UIFactory.Image(selected, side, "item_" + selected, 0, 208, 180, 160);
            UIFactory.Text(side, d.name, 0, 98, 420, 50, 36, TextAlignmentOptions.Center, true);
            UIFactory.Text(side, d.text, 0, 38, 410, 76, 24).color = UIFactory.InkSoft;
            if (selected == "goldene_erdbeere") { UIFactory.Text(side, "Die Goldene Erdbeere ist unverkäuflich. Sie gehört zu dir.", 0, -80, 400, 120, 28); return; }
            int price = MarketSimulator.Price(selected);
            int trend = MarketSimulator.Trend(selected);
            UIFactory.Price(side, price, 0, 0, -34, 34);
            UIFactory.Text(side, MarketSimulator.IsWanted(selected) ? "Heute besonders gefragt!" : trend > 0 ? "Heute ein guter Preis" : trend < 0 ? "Heute etwas günstiger" : "Üblicher Preis", 0, -76, 420, 34, 23).color = trend > 0 ? UIFactory.Good : UIFactory.InkSoft;
            UIFactory.Round(side, "wood", "icon_minus", -160, -128, 84, () => { amount--; Side(); });
            UIFactory.Text(side, amount + " / " + have, 0, -128, 200, 54, 36);
            UIFactory.Round(side, "wood", "icon_plus", 160, -128, 84, () => { amount++; Side(); });
            UIFactory.Button(side, "ui_btn_wood", "Alles", 130, -200, 160, 62, () => { amount = have; Side(); }, 28);
            UIFactory.Button(side, "ui_btn_wood", "10", -130, -200, 160, 62, () => { amount = Mathf.Min(have, 10); Side(); }, 28);
            UIFactory.Button(side, "ui_btn_green", UIFactory.Number(price * amount), 0, -264, 330, 74, () =>
            {
                if (!MarketSimulator.Sell(selected, amount)) return;
                AudioManager.Play("taler");
                amount = 1;
                List();
            }, 34, "icon_taler");
        }
    }
}
