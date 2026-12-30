using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Gemalte Karte des Tals: offene Gebiete besuchen, neue Gebiete erschließen.</summary>
    public class ZoneMapUI : UIWindow
    {
        public static ZoneMapUI Instance { get; private set; }
        protected override string Title { get { return "Das Erdbeertal"; } }
        protected override Vector2 Size { get { return new Vector2(1480, 960); } }

        // Lage auf der Karte (Anteil an Breite und Höhe, Ursprung unten links)
        private static readonly Vector2[] Spots = 
        {
            new Vector2(0.47f, 0.40f), new Vector2(0.15f, 0.36f), new Vector2(0.17f, 0.65f), new Vector2(0.84f, 0.38f), new Vector2(0.82f, 0.68f), new Vector2(0.50f, 0.86f),
            new Vector2(0.33f, 0.13f), new Vector2(0.82f, 0.13f), new Vector2(0.16f, 0.88f), new Vector2(0.84f, 0.88f),
            new Vector2(0.45f, 0.45f), new Vector2(0.77f, 0.40f) // zweites Kartenblatt
        };
        private const int FirstPage = 10;
        private RectTransform map, pins;
        private Image picture;
        private bool second;
        private Button turn;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            Image m = UIFactory.Image("Karte", frame, "karte", 0, -26, 1290, 820);
            picture = m;
            map = m.rectTransform;
            pins = UIFactory.Rect("Orte", map, 0, 0, 10, 10);
            turn = UIFactory.Button(frame, "ui_btn_gold", "Weiter zum Meer", 0, -448, 460, 88, () => { second = !second; AudioManager.Play("seite"); Refresh(); }, 32, "icon_karte");
        }

        public override void Open() { second = GameManager.Save.currentZone > FirstPage; base.Open(); }

        public override void Refresh()
        {
            UIFactory.SetSprite(picture, second ? "karte2" : "karte");
            UIFactory.Label(turn).text = second ? "Zurück ins Tal" : "Weiter zum Meer";
            UIFactory.Clear(pins);
            foreach (ZoneData zd in GameDatabase.Zones.zones)
            {
                ZoneData z = zd;
                if (z.id > FirstPage != second) continue;
                Vector2 s = Spots[z.id - 1];
                float x = (s.x - 0.5f) * 1290;
                float y = (s.y - 0.5f) * 820;
                bool open = ZoneManager.IsOpen(z.id);
                bool here = GameManager.Save.currentZone == z.id;
                Image card = UIFactory.Panel(pins, here ? "ui_card_sel" : open ? "ui_card" : "ui_card_dark", x, y - 34, 330, 108);
                UIFactory.Text(card.transform, z.name, 0, 22, 300, 44, 27, TextAlignmentOptions.Center, true);
                string why = open ? "" : ZoneManager.WhyNotOpen(z.id);
                UIFactory.Text(card.transform, here ? "Hier bist du gerade" : open ? "Besuchen" : why.Length > 0 ? why : UIFactory.Number(z.cost) + " Hof-Taler", 0, -20, 300, 38, 23).color = open ? UIFactory.Good : UIFactory.InkSoft;
                if (!open) UIFactory.Image("Schloss", card.transform, "icon_schloss", 0, 76, 62, 62);
                else if (here) UIFactory.Image("Heike", card.transform, HeikeVisualBuilder.Portrait("froehlich"), 0, 104, 108, 118);
                var b = card.gameObject.AddComponent<Button>();
                b.targetGraphic = card;
                card.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => Click(z));
            }
        }

        private void Click(ZoneData z)
        {
            if (ZoneManager.IsOpen(z.id))
            {
                Close();
                if (FarmSceneController.Instance != null) FarmSceneController.Instance.GoTo(z.id);
                return;
            }
            ConfirmPopup.Ask(z.name, z.text + "\n" + z.bonus, "zone_" + z.id, "Erschließen", () =>
            {
                if (!ZoneManager.OpenZone(z.id)) return;
                AudioManager.Play("quest");
                Close();
                if (FarmSceneController.Instance != null) FarmSceneController.Instance.GoTo(z.id);
                if (z.hello.Count > 0) DialogueSystem.Play(z.name, z.hello);
            }, z.cost, ZoneManager.WhyNotOpen(z.id));
        }
    }
}
