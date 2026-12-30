using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Der Adventskalender des Tals: vierundzwanzig Türchen mit kleinen Grüßen.</summary>
    public class AdventUI : UIWindow
    {
        public static AdventUI Instance { get; private set; }
        protected override string Title { get { return "Adventskalender"; } }
        protected override Vector2 Size { get { return new Vector2(1620, 940); } }

        private RectTransform doors;
        private TextMeshProUGUI note;
        private DoorData last;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            doors = UIFactory.Rect("Türchen", frame, 0, 70, 10, 10);
            Image c = UIFactory.Panel(frame, "ui_card_sel", 0, -366, 1500, 120, false);
            note = UIFactory.Text(c.transform, "", 0, 0, 1420, 96, 32);
        }

        public override void Open() { last = null; base.Open(); }

        public override void Refresh()
        {
            UIFactory.Clear(doors);
            foreach (DoorData entry in GameDatabase.Calendar.advent)
            {
                DoorData d = entry;
                int i = d.day - 1;
                bool open = AdventSystem.IsOpen(d.day);
                bool can = AdventSystem.CanOpen(d.day);
                Image c = UIFactory.Panel(doors, open ? "ui_card" : can ? "ui_card_sel" : "ui_card_dark", -654 + i % 8 * 187, 214 - i / 8 * 204, 178, 194);
                if (open)
                {
                    UIFactory.Image("Gabe", c.transform, Art.ItemSprite(d.gift.id), 0, 16, 112, 106);
                    UIFactory.Text(c.transform, UIFactory.Number(AdventSystem.Amount(d)) + "x", 34, -66, 100, 40, 27, TextAlignmentOptions.Right, true);
                    UIFactory.Text(c.transform, d.day.ToString(), -60, -66, 50, 40, 25).color = UIFactory.InkSoft;
                }
                else
                {
                    UIFactory.Text(c.transform, d.day.ToString(), 0, can ? 26 : 0, 150, 100, d.day == 24 ? 78 : 64, TextAlignmentOptions.Center, true).color = can ? UIFactory.Bad : UIFactory.InkSoft;
                    if (can) UIFactory.Image("Schleife", c.transform, "icon_geschenk", 0, -52, 62, 62);
                }
                var b = c.gameObject.AddComponent<Button>();
                b.targetGraphic = c;
                c.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => Tap(d));
                if (open && d == last) CozyTween.Pop(c.transform, 0.7f, 0.5f);
            }
            note.text = last != null ? last.text : AdventSystem.Waiting ? "Tipp auf ein Türchen mit Schleife. Verpasste Türchen darfst du bis nach Weihnachten nachholen." : AdventSystem.AllOpen ? "Alle Türchen sind offen. Das ganze Tal wünscht dir frohe Weihnachten!" : "Morgen geht das nächste Türchen auf. Pünktchen zappelt schon.";
        }

        private void Tap(DoorData d)
        {
            if (AdventSystem.Open(d))
            {
                last = d;
                AudioManager.Play("glitzer");
                Haptics.Light();
                if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Rain(24, "fx_flocke", "fx_funkel");
            }
            else if (AdventSystem.IsOpen(d.day)) last = d;
            else { EventBus.RaiseToast("Noch nicht! Dieses Türchen geht erst am " + d.day + ". Dezember auf.", "icon_schloss"); return; }
            Refresh();
        }
    }
}
