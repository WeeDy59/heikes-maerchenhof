using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Infokarte für Ställe, Bäume, Haus und Schmuck: füttern, streicheln, ausbauen, verschieben, einlagern.</summary>
    public class ObjectInfoUI : UIWindow
    {
        public static ObjectInfoUI Instance { get; private set; }
        protected override string Title { get { return "Mein Hof"; } }
        protected override Vector2 Size { get { return new Vector2(1240, 760); } }

        private PlacedObject target;
        private RectTransform body;
        
        private UIFactory.Bar bar;
        private bool wasReady;

        protected override void Awake() { Instance = this; }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, 0, 10, 10); }
        public void OpenFor(PlacedObject o) { target = o; Open(); }

        public override void Refresh()
        {
            if (target == null) return;
            BuildDef d = BuildCatalog.Get(target.id);
            titleLabel.text = d.Name;
            UIFactory.Clear(body);
            
            bar = null;
            wasReady = Ready();
            UIFactory.Image("Bild", body, BuildCatalog.SpriteKey(d, target), -350, 60, 420, 340);
            if (d.Kind == BuildKind.Stable || d.Id == "haus") UIFactory.Text(body, "Stufe " + target.level + " von 3", -350, -140, 380, 44, 28, TextAlignmentOptions.Center, true);
            UIFactory.Text(body, d.Id == "haus" && target.level > 1 ? GameDatabase.Buildings.upgrades.Find(u => u.stage == target.level).text : d.Text, 210, 210, 640, 90, 28).color = UIFactory.InkSoft;
            if (d.Kind == BuildKind.Stable) Stable();
            else if (d.Kind == BuildKind.Tree) Tree();
            else if (d.Id == LuckSystem.Id) UIFactory.Text(body, LuckSystem.Ready ? "Da steckt gerade ein Geschenk drin!" : "Das nächste Geschenk ist in " + GameTime.Format(LuckSystem.Wait) + " da.\nSchenkt deinem Hof " + d.Charm * (target.zone == 4 ? 2 : 1) + " Charme.", 210, 70, 640, 110, 30);
            else if (d.Charm > 0) UIFactory.Text(body, "Schenkt deinem Hof " + d.Charm * (target.zone == 4 ? 2 : 1) + " Charme.", 210, 70, 600, 60, 32);
            else if (d.Id == "kompost") UIFactory.Text(body, "Alle 15 Minuten entsteht hier eine Portion Hof-Mist, bis zu sechs auf Vorrat.", 210, 70, 600, 90, 28);
            Actions(d);
        }

        private bool Ready()
        {
            return target != null && (target.id.StartsWith("stall_") ? AnimalStable.IsReady(target) : target.id.StartsWith("baum_") && TreeSystem.IsRipe(target));
        }

        private void Stable()
        {
            AnimalData a = AnimalStable.Kind(target);
            bar = UIFactory.Progress(body, 210, 110, 560, 50, "ui_bar_fill", 28);
            UIFactory.Image("Produkt", body, "item_" + a.product, 530, 112, 80, 80);
            if (AnimalStable.IsHungry(target))
            {
                UIFactory.ItemChip(body, a.feed, InventoryManager.Count(a.feed), AnimalStable.FeedNeeded(target), -36, 24, 104);
                UIFactory.Button(body, "ui_btn_green", "Füttern", 156, 20, 246, 88, () => { if (AnimalStable.Feed(target)) { AudioManager.PlayAnimal(a.id); Refresh(); } }, 34, "icon_futter");
            }
            else if (AnimalStable.IsReady(target))
                UIFactory.Button(body, "ui_btn_gold", "Einsammeln", 100, 20, 330, 88, () => { AnimalStable.Collect(target); AudioManager.Play("plopp"); Refresh(); }, 34, "item_" + a.product);
            else UIFactory.Text(body, "Alle sind satt und zufrieden.", 90, 20, 380, 80, 28);
            UIFactory.Button(body, "ui_btn_red", "Streicheln", 422, 20, 266, 88, () =>
            {
                AnimalStable.Pet(target);
                if (HeikeController.Instance != null) HeikeController.Instance.Enqueue(target, HeikePose.Pet, null);
                Close();
            }, 32, "icon_herz");
            SlowTick();
        }

        private void Tree()
        {
            TreeData t = GameDatabase.Tree(target.id.Substring(5));
            bar = UIFactory.Progress(body, 210, 90, 560, 50, "ui_bar_fill", 28);
            UIFactory.Image("Frucht", body, "item_" + t.fruit, 530, 92, 80, 80);
            SlowTick();
        }

        protected override void SlowTick()
        {
            if (target == null || bar == null) return;
            if (Ready() != wasReady) { Refresh(); return; }
            long now = GameTime.Now;
            bool stable = target.id.StartsWith("stall_");
            if (target.ready == 0) bar.Set(0f, "Die Tiere freuen sich auf ihr Futter.");
            else if (target.ready <= now) bar.Set(1f, stable ? "Fertig!" : "Reif!");
            else bar.Set((now - target.start) / (float)Mathf.Max(1, target.ready - target.start), "Noch " + GameTime.Format(target.ready - now));
        }

        private void Actions(BuildDef d)
        {
            UpgradeSystem.Offer u = UpgradeSystem.Next(target);
            if (u != null)
            {
                Image card = UIFactory.Panel(body, "ui_card_dark", 210, -110, 660, 128, false);
                UIFactory.Text(card.transform, u.Name, -120, 34, 390, 40, 28, TextAlignmentOptions.Left, true);
                UIFactory.Text(card.transform, u.Text, -120, -20, 390, 66, 21, TextAlignmentOptions.TopLeft);
                Button b = UIFactory.Button(card.transform, "ui_btn_gold", u.Blocked.StartsWith("Ab") ? u.Blocked : UIFactory.Number(u.Cost), 200, 0, 220, 84, () => ConfirmPopup.AskUpgrade(target, Refresh), 30, u.Blocked.StartsWith("Ab") ? "icon_schloss" : "icon_taler");
                b.interactable = !u.Blocked.StartsWith("Ab");
            }
            bool fix = target.id == "haus" || target.id == "brunnen";
            UIFactory.Button(body, "ui_btn_wood", "Verschieben", fix ? 0 : -350, -262, 310, 90, () => { PlacedObject o = target; Close(); BuildMode.Instance.StartMove(o); }, 30, "icon_verschieben");
            if (fix) return;
            UIFactory.Button(body, "ui_btn_wood", "Ins Lager", 0, -262, 310, 90, () => { if (FarmGridManager.Store(target)) Close(); }, 30, "icon_lager");
            UIFactory.Button(body, "ui_btn_wood", "Verkaufen", 350, -262, 310, 90, () => ConfirmPopup.Ask("Verkaufen?", d.Name + " bringt dir " + UIFactory.Number(FarmGridManager.SellValue(d)) + " Hof-Taler. Einlagern ist kostenlos.", BuildCatalog.SpriteKey(d, target), "Verkaufen", () => { if (FarmGridManager.Sell(target)) Close(); }), 30, "icon_taler");
        }
    }
}
