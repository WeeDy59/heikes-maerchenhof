using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Freundliche Rückfrage mit Bild – für Reparaturen, Wildnis, Hindernisse, Ausbauten und Wichtiges.</summary>
    public class ConfirmPopup : UIWindow
    {
        public static ConfirmPopup Instance { get; private set; }
        protected override string Title { get { return "Einen Moment"; } }
        protected override Vector2 Size { get { return new Vector2(1000, 640); } }

        private string head, text, picture, yes;
        private Action action;
        private int cost;
        private string blocked = "";
        private RectTransform body;

        protected override void Awake() { Instance = this; }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, 0, 10, 10); }

        public static void Ask(string head, string text, string picture, string yes, Action action, int cost = 0, string blocked = "")
        {
            if (Instance == null) { if (blocked.Length == 0 && action != null) action(); return; }
            Instance.head = head;
            Instance.text = text;
            Instance.picture = picture;
            Instance.yes = yes;
            Instance.action = action;
            Instance.cost = cost;
            Instance.blocked = blocked;
            Instance.Open();
        }

        public override void Refresh()
        {
            titleLabel.text = head;
            UIFactory.Clear(body);
            UIFactory.Image("Bild", body, picture, -300, 40, 320, 300);
            TextMeshProUGUI t = UIFactory.Text(body, text, 160, 90, 540, 230, 32);
            t.alignment = TextAlignmentOptions.Center;
            if (cost > 0) UIFactory.Price(body, cost, 0, 170, -62, 46);
            if (blocked.Length > 0) UIFactory.Text(body, blocked, 160, -118, 560, 50, 28).color = UIFactory.Bad;
            Button ok = UIFactory.Button(body, "ui_btn_green", yes, 210, -208, 380, 104, () => { Action a = action; Close(); if (a != null) a(); }, 36);
            ok.interactable = blocked.Length == 0;
            UIFactory.Button(body, "ui_btn_wood", "Später", -220, -208, 300, 104, Close, 36);
        }

        public static void AskParcel(int zone, int parcel)
        {
            if (!ZoneManager.TouchesFreeLand(zone, parcel)) { EventBus.RaiseToast("Leg zuerst die Wildnis direkt neben deinem Hof frei.", "wild_1"); return; }
            int c = ZoneManager.ParcelCost(zone);
            List<string> f = GameDatabase.Zone(zone).finds;
            int lv = ZoneManager.ParcelLevel(zone);
            string block = GameManager.Save.level < lv ? "Ab Level " + lv : !GameManager.CanPay(c) ? "Es fehlen noch " + UIFactory.Number(c - GameManager.Save.taler) + " Hof-Taler." : "";
            Ask("Wildnis freilegen?", "Hier ist Platz für Beete, Ställe und neue Träume.\nIm Gestrüpp wachsen zum Beispiel " + GameDatabase.ItemName(f[0], 2) + " und " + GameDatabase.ItemName(f[1], 2) + ".", "wild_1", "Freilegen", () => { if (ZoneManager.ClearParcel(zone, parcel)) { AudioManager.Play("quest"); Haptics.Light(); } }, c, block);
        }

        public static void AskObstacle(PlacedObject o)
        {
            BuildDef d = BuildCatalog.Get(o.id);
            Ask(d.Name, d.Text, d.Id, "Wegräumen", () =>
            {
                HeikeController h = HeikeController.Instance;
                Action work = () => { if (FarmGridManager.Clear(o)) { AudioManager.Play("bauen"); if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Burst("fx_staub", FarmGridManager.WorldOf(o), 12, 0.5f); } };
                if (h != null) h.Enqueue(o, HeikePose.Harvest, work);
                else work();
            }, d.Cost, GameManager.CanPay(d.Cost) ? "" : "Dafür fehlen noch ein paar Hof-Taler.");
        }

        public static void AskRepair(string id)
        {
            RepairData r = GameDatabase.Repair(id);
            string pic = id == "brunnen" ? "bld_well" : id == "bruecke" ? "bld_bridge" : id == "quelle" ? "bld_quelle" : id == "bootshaus" ? "bld_boathouse" : id == "sternwarte" ? "bld_observatory" : "bld_" + id;
            Ask(r.name, r.text, pic, "Reparieren", () =>
            {
                if (!ZoneManager.Repair(id)) return;
                AudioManager.Play("quest");
                if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.PetalRain(40);
            }, r.cost, ZoneManager.WhyNotRepair(id));
        }

        public static void AskUpgrade(PlacedObject o, Action after)
        {
            UpgradeSystem.Offer u = UpgradeSystem.Next(o);
            if (u == null) return;
            var next = new PlacedObject { id = o.id, level = o.level + 1, ready = o.ready, rotated = o.rotated };
            Ask(u.Name, u.Text, BuildCatalog.SpriteKey(BuildCatalog.Get(o.id), next), "Ausbauen", () =>
            {
                if (!UpgradeSystem.Buy(o)) return;
                AudioManager.Play("quest");
                if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Burst("fx_funkel", FarmGridManager.WorldOf(o) + new Vector3(0f, 0.8f, 0f), 24, 1.6f);
                if (after != null && ObjectInfoUI.Instance != null) after();
            }, u.Cost, u.Blocked);
        }
    }
}
