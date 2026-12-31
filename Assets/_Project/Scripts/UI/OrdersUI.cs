using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Bestellungen am Verkaufsstand. Niemand drängelt, und Absagen nimmt keiner übel.</summary>
    public class OrdersUI : UIWindow
    {
        public static OrdersUI Instance { get; private set; }
        protected override string Title { get { return "Kundschaft am Stand"; } }
        protected override Vector2 Size { get { return new Vector2(1680, 880); } }
        protected override PlacedObject MoveTarget { get { return GameManager.Save.objects.Find(o => o.id == "stand" && o.zone == GameManager.Save.currentZone); } }
        private RectTransform body;

        protected override void Awake() { Instance = this; }
        private void OnEnable() { EventBus.OrdersChanged += Changed; }
        private void OnDisable() { EventBus.OrdersChanged -= Changed; }
        private void Changed() { if (IsOpen) Refresh(); }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, -20, 10, 10); }

        public override void Refresh()
        {
            UIFactory.Clear(body);
            if (!CustomerOrderSystem.Open)
            {
                UIFactory.Image("Stand", body, "bld_stand", 0, 90, 460, 380);
                UIFactory.Text(body, "Noch steht hier kein Verkaufsstand.\nIm Hofladen unter „Gebäude“ kannst du ihn bauen, sobald du Level " + BuildCatalog.Get("stand").Level + " erreicht hast.", 0, -210, 1100, 130, 34);
                return;
            }
            List<OrderState> list = GameManager.Save.orders;
            if (list.Count == 0)
            {
                UIFactory.Image("Clara", body, "portrait_clara_froehlich", 0, 80, 380, 400);
                UIFactory.Text(body, "Gerade ist niemand da. Bestimmt schaut gleich jemand vorbei!", 0, -200, 1000, 80, 34);
                return;
            }
            for (int i = 0; i < list.Count; i++) Card(list[i], (i - (list.Count - 1) * 0.5f) * 396);
        }

        private void Card(OrderState o, float x)
        {
            Image card = UIFactory.Panel(body, "ui_card", x, 0, 384, 730, false);
            Transform c = card.transform;
            UIFactory.Image("Person", c, o.look + "_2", 0, 262, 230, 250);
            UIFactory.Text(c, o.customer, 0, 136, 340, 46, 32, TMPro.TextAlignmentOptions.Center, true);
            UIFactory.Text(c, o.greeting, 0, 74, 344, 84, 22).color = UIFactory.InkSoft;
            for (int k = 0; k < o.wishes.Count; k++)
            {
                float y = -58 + ((o.wishes.Count - 1) * 0.5f - k) * 56;
                int have = InventoryManager.Count(o.wishes[k].id), need = o.wishes[k].count;
                UIFactory.Image("Wunsch", c, "item_" + o.wishes[k].id, -140, y, 60, 56);
                UIFactory.Text(c, need + " " + GameDatabase.ItemName(o.wishes[k].id, need), 0, y, 210, 50, 26, TMPro.TextAlignmentOptions.Left);
                UIFactory.Text(c, have.ToString(), 142, y, 66, 46, 26).color = have >= need ? UIFactory.Good : UIFactory.Bad;
            }
            UIFactory.Price(c, o.taler, 0, -78, -172, 34);
            UIFactory.Text(c, UIFactory.Number(o.ep) + " EP", 106, -172, 130, 44, 30).color = UIFactory.Good;
            Button ok = UIFactory.Button(c, "ui_btn_green", "Verkaufen", 0, -244, 300, 86, () =>
            {
                string thanks = CustomerOrderSystem.Serve(o);
                if (thanks == null) return;
                AudioManager.Play("taler");
                Haptics.Light();
                EventBus.RaiseToast(o.customer + ": „" + thanks + "“", "icon_herz");
                Refresh();
            }, 32);
            ok.interactable = CustomerOrderSystem.CanServe(o);
            UIFactory.Button(c, "ui_btn_wood", "Heute nicht", 0, -322, 230, 62, () =>
            {
                EventBus.RaiseToast(o.customer + ": „" + CustomerOrderSystem.Decline(o) + "“", "icon_handschlag");
                Refresh();
            }, 26);
        }
    }
}
