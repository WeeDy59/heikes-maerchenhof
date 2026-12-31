using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Werkstuben-Fenster: Rezepte links, Warteschlange unten, Ausbau oben rechts.</summary>
    public class WorkshopUI : UIWindow
    {
        public static WorkshopUI Instance { get; private set; }
        protected override string Title { get { return "Werkstube"; } }
        protected override Vector2 Size { get { return new Vector2(1660, 940); } }

        protected PlacedObject target;
        protected override PlacedObject MoveTarget { get { return target; } }
        private RectTransform content, queue;
        private ScrollRect scroll;
        private readonly List<UIFactory.Bar> bars = new List<UIFactory.Bar>();
        private int shownReady;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            content = UIFactory.Scroll(frame, 0, 88, 1530, 520, out scroll);
            queue = UIFactory.Rect("Warteschlange", frame, 0, -308, 1530, 230);
        }

        public void OpenFor(PlacedObject o) { target = o; Open(); }

        public override void Refresh()
        {
            if (target == null) return;
            titleLabel.text = BuildCatalog.Get(target.id).Name;
            UIFactory.Clear(content);
            List<RecipeData> list = WorkshopSystem.Recipes(target.id);
            for (int i = 0; i < list.Count; i++) Recipe(list[i], i);
            UIFactory.SetHeight(content, 10 + (list.Count + 1) / 2 * 262);
            Queue();
        }

        private void Recipe(RecipeData r, int i)
        {
            bool open = r.level <= GameManager.Save.level;
            Image card = UIFactory.Panel(content, open ? "ui_card" : "ui_card_dark", 0, 0, 750, 252);
            UIFactory.Top(card.rectTransform, i % 2 == 0 ? -382 : 382, 4 + i / 2 * 262);
            UIFactory.Image(r.id, card.transform, "item_" + r.id, -280, 16, 160, 150);
            UIFactory.Text(card.transform, (r.amount > 1 ? r.amount + "x " : "") + r.name, 90, 88, 510, 48, 33, TextAlignmentOptions.Left, true);
            if (!open)
            {
                UIFactory.Image("Schloss", card.transform, "icon_schloss", -130, -20, 60, 60);
                UIFactory.Text(card.transform, "Ab Level " + r.level, 60, -20, 300, 50, 30, TextAlignmentOptions.Left);
                return;
            }
            UIFactory.Image("Uhr", card.transform, "icon_uhr", -146, 40, 36, 36);
            UIFactory.Text(card.transform, GameTime.Format(WorkshopSystem.Seconds(target, r)), -30, 40, 180, 36, 25, TextAlignmentOptions.Left).color = UIFactory.InkSoft;
            UIFactory.Text(card.transform, "In der Scheune: " + InventoryManager.Count(r.id), 210, 40, 270, 36, 23, TextAlignmentOptions.Right).color = UIFactory.InkSoft;
            for (int k = 0; k < r.ingredients.Count; k++) UIFactory.ItemChip(card.transform, r.ingredients[k].item, InventoryManager.Count(r.ingredients[k].item), r.ingredients[k].amount, -116 + k * 118, -44, 96);
            Button b = UIFactory.Button(card.transform, "ui_btn_green", target.id == "muehle" ? "Mahlen" : "Los geht’s", 258, -52, 196, 88, () => { if (WorkshopSystem.Start(target, r)) { AudioManager.Play("bauen"); Refresh(); } }, 29);
            b.interactable = WorkshopSystem.HasIngredients(r) && target.jobs.Count < WorkshopSystem.Slots(target);
        }

        private void Queue()
        {
            UIFactory.Clear(queue);
            bars.Clear();
            UIFactory.Panel(queue, "ui_card_dark", 0, 0, 1540, 226, false);
            int slots = WorkshopSystem.Slots(target);
            shownReady = WorkshopSystem.ReadyCount(target);
            for (int i = 0; i < slots; i++)
            {
                float x = -680 + i * 158;
                UIFactory.Panel(queue, "ui_card", x, 24, 146, 146, false);
                if (i >= target.jobs.Count) { UIFactory.Text(queue, "frei", x, 24, 110, 40, 24).color = new Color(0.5f, 0.34f, 0.22f, 0.55f); bars.Add(null); continue; }
                UIFactory.Image("Auftrag", queue, "item_" + target.jobs[i].recipe, x, 24, 112, 104);
                bars.Add(UIFactory.Progress(queue, x, -72, 146, 34, "ui_bar_fill", 20));
            }
            UpgradeSystem.Offer u = UpgradeSystem.Next(target);
            if (shownReady > 0) UIFactory.Button(queue, "ui_btn_gold", "Abholen", 600, u != null ? 56 : 0, 280, 86, () => { WorkshopSystem.Collect(target); AudioManager.Play("plopp"); Refresh(); }, 34);
            if (u != null)
            {
                Button b = UIFactory.Button(queue, "ui_btn_wood", "Ausbauen (Stufe " + (target.level + 1) + ")", 600, shownReady > 0 ? -44 : 0, 300, 86, () => ConfirmPopup.AskUpgrade(target, Refresh), 26);
                b.interactable = u.Blocked.Length == 0 || !u.Blocked.StartsWith("Ab");
            }
            SlowTick();
        }

        protected override void SlowTick()
        {
            if (target == null) return;
            if (WorkshopSystem.ReadyCount(target) != shownReady) { Refresh(); return; }
            long now = GameTime.Now;
            for (int i = 0; i < bars.Count && i < target.jobs.Count; i++)
            {
                if (bars[i] == null) continue;
                CraftJob j = target.jobs[i];
                if (j.ready <= now) bars[i].Set(1f, "Fertig");
                else if (j.start > now) bars[i].Set(0f, "wartet");
                else bars[i].Set((now - j.start) / (float)Mathf.Max(1, j.ready - j.start), GameTime.Format(j.ready - now));
            }
        }
    }
}
