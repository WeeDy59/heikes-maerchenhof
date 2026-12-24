using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Saatgut oder Dünger auswählen. Danach einfach über die Beete wischen.</summary>
    public class SeedPickerUI : UIWindow
    {
        public static SeedPickerUI Instance { get; private set; }
        protected override string Title { get { return "Was säen wir heute?"; } }

        private RectTransform content;
        private ScrollRect scroll;
        private PlacedObject target;
        private bool fertilizer;

        protected override void Awake() { Instance = this; }
        protected override void Build() { content = UIFactory.Scroll(frame, 0, -34, 1360, 730, out scroll); }

        public void OpenFor(PlacedObject plot) { target = plot; fertilizer = false; Open(); }
        public void OpenFertilizer(PlacedObject plot) { target = plot; fertilizer = true; Open(); }

        public override void Refresh()
        {
            titleLabel.text = fertilizer ? "Was darf es sein?" : "Was säen wir heute?";
            UIFactory.Clear(content);
            if (fertilizer) { Fertilizers(); return; }
            int lv = GameManager.Save.level;
            var list = GameDatabase.Crops.crops.FindAll(c => c.storyOnly ? CropSystem.IsUnlocked(c) : c.level <= lv + 4);
            list.Sort((a, b) => a.level.CompareTo(b.level));
            int i = 0;
            foreach (CropData c in list)
            {
                CropData crop = c;
                bool open = CropSystem.IsUnlocked(c);
                Image card = UIFactory.Panel(content, open ? "ui_card" : "ui_card_dark", 0, 0, 262, 330);
                UIFactory.Top(card.rectTransform, -544 + i % 5 * 272, 6 + i / 5 * 342);
                UIFactory.Image(c.id, card.transform, "item_" + c.id, 0, 62, 140, 130).color = open ? Color.white : new Color(1, 1, 1, 0.45f);
                UIFactory.Text(card.transform, c.name, 0, -26, 236, 44, 28, TextAlignmentOptions.Center, true);
                int zone = target != null ? target.zone : GameManager.Save.currentZone;
                UIFactory.Text(card.transform, open ? "Reif in " + GameTime.Format(CropSystem.GrowSeconds(c, zone)) : "Ab Level " + c.level, 0, -66, 236, 34, 23).color = UIFactory.InkSoft;
                if (open) UIFactory.Price(card.transform, c.seedCost, 0, 10, -112, 30);
                else UIFactory.Image("Schloss", card.transform, "icon_schloss", 0, -114, 54, 54);
                if (open)
                {
                    var b = card.gameObject.AddComponent<Button>();
                    b.targetGraphic = card;
                    card.gameObject.AddComponent<CozyButton>();
                    b.onClick.AddListener(() => Pick(crop));
                    int have = InventoryManager.Count(c.id);
                    if (have > 0) UIFactory.Text(card.transform, have + "x", 88, 132, 80, 34, 24).color = UIFactory.InkSoft;
                }
                i++;
            }
            UIFactory.SetHeight(content, 20 + (i + 4) / 5 * 342);
        }

        private void Pick(CropData c)
        {
            FarmInteractionController f = FarmInteractionController.Instance;
            PlacedObject plot = target;
            Close();
            if (f == null) return;
            f.SetTool(plot == null ? FarmTool.Saeen : FarmTool.Hand, c.id);
            GameManager.Save.lastCrop = c.id;
            if (plot != null) f.Do(plot, FarmTool.Saeen);
            else EventBus.RaiseToast("Wisch über freie Beete, um " + c.plural + " zu säen.", "item_" + c.id);
        }

        private void Fertilizers()
        {
            string[] ids = { "hofmist", "feenduenger", "zaubergiesskanne" };
            string[] info = { "15 % schneller reif", "Sofort reif", "Doppelte Ernte" };
            for (int i = 0; i < 3; i++)
            {
                string id = ids[i];
                int have = InventoryManager.Count(id);
                Image card = UIFactory.Panel(content, "ui_card", 0, 0, 420, 560);
                UIFactory.Top(card.rectTransform, -440 + i * 440, 60);
                UIFactory.Image(id, card.transform, "item_" + id, 0, 120, 220, 200);
                UIFactory.Text(card.transform, GameDatabase.ItemName(id), 0, -20, 380, 56, 38, TextAlignmentOptions.Center, true);
                UIFactory.Text(card.transform, info[i] + "\nIn der Scheune: " + have, 0, -90, 380, 80, 28);
                Button b = UIFactory.Button(card.transform, "ui_btn_green", "Benutzen", 0, -200, 280, 96, () =>
                {
                    FarmInteractionController f = FarmInteractionController.Instance;
                    PlacedObject plot = target;
                    Close();
                    f.FertilizerItem = id;
                    if (plot != null) { f.Do(plot, FarmTool.Duengen); EventBus.RaiseSettings(); }
                    else { f.SetTool(FarmTool.Duengen); EventBus.RaiseToast("Wisch über deine Pflanzen, um sie zu verwöhnen.", "item_" + id); }
                });
                b.interactable = have > 0;
            }
            UIFactory.SetHeight(content, 700);
        }
    }
}
