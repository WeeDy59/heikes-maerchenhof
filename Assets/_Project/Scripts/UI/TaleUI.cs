using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Märchenstunde: große Schrift, ein Bild und umblättern, so oft man möchte.</summary>
    public class TaleUI : UIWindow
    {
        public static TaleUI Instance { get; private set; }
        protected override string Title { get { return ""; } }
        protected override bool HasRibbon { get { return false; } }
        protected override string FrameSprite { get { return "ui_letter"; } }
        protected override Vector2 Size { get { return new Vector2(1500, 900); } }

        private TaleData tale;
        private int page;
        private TextMeshProUGUI head, text, teller, count;
        private Image picture, face;
        private Button back, next;

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            head = UIFactory.Text(frame, "", 0, 346, 1160, 70, 46, TextAlignmentOptions.Center, true);
            picture = UIFactory.Image("Bild", frame, "", -480, 130, 270, 270);
            face = UIFactory.Image("Gesicht", frame, "", -480, -168, 220, 236);
            teller = UIFactory.Text(frame, "", -480, -308, 330, 44, 27);
            teller.color = UIFactory.InkSoft;
            text = UIFactory.Text(frame, "", 160, 40, 880, 500, 42, TextAlignmentOptions.Left);
            count = UIFactory.Text(frame, "", 160, -288, 200, 44, 28);
            count.color = UIFactory.InkSoft;
            back = UIFactory.Button(frame, "ui_btn_wood", "Zurück", -110, -290, 280, 92, () => Turn(-1), 34);
            next = UIFactory.Button(frame, "ui_btn_green", "Umblättern", 440, -290, 320, 92, () => Turn(1), 34);
        }

        public void Tell(TaleData t) { tale = t; page = 0; Open(); }

        private void Turn(int by)
        {
            if (tale == null) return;
            if (page + by >= tale.pages.Count) { TaleData t = tale; Close(); TaleSystem.Finish(t); return; }
            page = Mathf.Max(0, page + by);
            AudioManager.Play("seite");
            Refresh();
        }

        public override void Refresh()
        {
            if (tale == null) return;
            head.text = tale.title;
            UIFactory.SetSprite(picture, "item_" + tale.picture);
            UIFactory.SetSprite(face, DialogueUI.Portrait(tale.teller, page == 0 ? "froehlich" : "neugierig"));
            teller.text = tale.teller == "heike" ? "Von dir selbst erzählt" : "Erzählt von " + GameDatabase.SpeakerName(tale.teller);
            text.text = tale.pages[page];
            count.text = page + 1 + " von " + tale.pages.Count;
            back.gameObject.SetActive(page > 0);
            UIFactory.Label(next).text = page == tale.pages.Count - 1 ? "Ende gut" : "Umblättern";
        }
    }
}
