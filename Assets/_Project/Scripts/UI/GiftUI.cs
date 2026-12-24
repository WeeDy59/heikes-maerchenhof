using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Tägliches Geschenk im Siebener-Kreis. Verpasste Tage kosten nichts.</summary>
    public class GiftUI : UIWindow
    {
        public static GiftUI Instance { get; private set; }
        protected override string Title { get { return "Dein Tagesgeschenk"; } }
        protected override Vector2 Size { get { return new Vector2(1540, 700); } }
        private RectTransform body;

        protected override void Awake() { Instance = this; }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, 0, 10, 10); }

        public override void Refresh()
        {
            UIFactory.Clear(body);
            DailyRewardSystem.Gift[] g = DailyRewardSystem.Gifts;
            bool can = DailyRewardSystem.Available;
            int index = DailyRewardSystem.Index;
            for (int i = 0; i < 7; i++)
            {
                bool now = can && i == index;
                Image c = UIFactory.Panel(body, now ? "ui_card_sel" : i < index ? "ui_card_dark" : "ui_card", (i - 3) * 202, 70, 194, 300, false);
                UIFactory.Text(c.transform, "Tag " + (i + 1), 0, 112, 170, 44, 28, TextAlignmentOptions.Center, true);
                UIFactory.Image("Geschenk", c.transform, Art.ItemSprite(g[i].Item), 0, 14, 130, 120);
                UIFactory.Text(c.transform, UIFactory.Number(g[i].Amount), 0, -76, 170, 44, 34, TextAlignmentOptions.Center, true);
                UIFactory.Text(c.transform, g[i].Item == "taler" ? "Hof-Taler" : g[i].Item == "stars" ? "Sternentaler" : GameDatabase.ItemName(g[i].Item, g[i].Amount), 0, -116, 178, 36, 20);
                if (i < index) UIFactory.Image("Haken", c.transform, "icon_haken", 62, 20, 60, 60);
                if (now) CozyTween.Pop(c.transform, 0.8f, 0.6f);
            }
            Button b = UIFactory.Button(body, can ? "ui_btn_green" : "ui_btn_grey", can ? "Auspacken" : "Bis morgen!", 0, -180, 420, 116, () =>
            {
                DailyRewardSystem.Gift got = DailyRewardSystem.Claim();
                if (got == null) return;
                AudioManager.Play("glitzer");
                if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.PetalRain(30);
                Refresh();
            }, 42, "icon_geschenk");
            b.interactable = can;
            UIFactory.Text(body, "Wenn du mal nicht da bist, geht nichts verloren. Es geht einfach beim nächsten Geschenk weiter.", 0, -276, 1300, 44, 25).color = UIFactory.InkSoft;
        }
    }
}
